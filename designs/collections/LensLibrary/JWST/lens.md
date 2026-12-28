# Telescope, mirrors, 3 elements, 116388 mm, f/16.6 (JWST)

- lens: LensLibrary/JWST
- source: LensLibrary
- example: LensLibrary design JWST
- type: telescope, mirrors
- elements: 3
- surfaces: conic, mirror
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 116388
- f_number: 16.6
- half_field_deg: 0.05667
- wavelength_um: 0.6, 1, 10, 28.5
- reading: LensLibrary

## Description

A model of the James Webb Space Telescope with three curved mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 7000.
- Fields, field angle in deg, in y: 0, 0.04, 0.0566667.
- Wavelengths: 0.6, 1, 10, 28.5 um. The main one is 0.6 um.
- Image: surface 6, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 7500 | air | 3507 | aperture, blocks rays closer than 407 or farther than 3500 from the axis, not used for the values below |
| 2 | -16000 | -7187.9 | mirror | 3500 | stop, conic |
| 3 | -1895.7 | 5672.4 | mirror | 364.9 | conic |
| 4 | infinity | 2455.3 | air | 55.94 | first image plane |
| 5 | -3320.9 | -5120.191518 | mirror | 230.1 | conic |
| 6 | infinity |  |  | 115.2 | second image plane, image |

| surface | K |
|---|---|
| 2 | -0.995737 |
| 3 | -1.716789 |
| 5 | -0.624719 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 116387.8 | mm | 116 | zemax | JWST.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -5120.192 | mm | 5.12 | zemax | JWST.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 115.1829 | mm | 1.15 | zemax | JWST.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/JWST.zmx` and
  `prescription_files/JWST.txt`. They were converted by a script.
- The mirrors are not those of the telescope as built, which has a focal length of 131.4 m (arXiv
  2301.01779).
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and corrected: meaning of the aperture at surface
  1; tolerance of `zemax_bf` (0.1%).
