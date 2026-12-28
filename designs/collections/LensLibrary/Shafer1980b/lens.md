# Telescope, mirrors, 2 elements, 125.004 mm, f/1.47 (Shafer1980b)

- lens: LensLibrary/Shafer1980b
- source: LensLibrary
- example: LensLibrary design Shafer1980b
- type: telescope, mirrors
- elements: 2
- surfaces: conic, mirror
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 125.004
- f_number: 1.47
- half_field_deg: 0.5
- wavelength_um: 0.55
- reading: LensLibrary

## Description

A two-mirror X-ray telescope after D. R. Shafer, 1980.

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
- Entrance pupil diameter 85.
- Fields, field angle in deg, in y: 0, 0.35, 0.5.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 4, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 10 | air | 42.59 |  |
| 2 | 44.74250959 | -5 | mirror | 42.77 | stop, conic, hole of radius 40 |
| 3 | 46.43269899 | 152.6576496 | mirror | 45.86 | conic, hole of radius 44 |
| 4 | infinity |  |  | 0.7998 | image |

| surface | K |
|---|---|
| 2 | -0.004642947843 |
| 3 | 0.01364625166 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 125.0038 | mm | 0.125 | zemax | Shafer1980b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 152.9423 | mm | 0.153 | zemax | Shafer1980b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.799772 | mm | 0.008 | zemax | Shafer1980b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Shafer1980b.zmx` and
  `prescription_files/Shafer1980b.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
