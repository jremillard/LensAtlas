# Telescope, mirrors, 2 elements, 149583 mm, f/13.7 (Keck_f13)

- lens: LensLibrary/Keck_f13
- source: LensLibrary
- example: LensLibrary design Keck_f13
- type: telescope, mirrors
- elements: 2
- surfaces: conic, mirror
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 149583
- f_number: 13.7
- half_field_deg: 0.02
- wavelength_um: 1
- reading: LensLibrary

## Description

The 10 m Keck telescope with its F/13.66 secondary mirror.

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
- Entrance pupil diameter 10949.
- Fields, field angle in deg, in y: 0, 0.02.
- Wavelengths: 1 um. The main one is 1 um.
- Image: surface 5, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 17500 | air | 5481 |  |
| 2 | -34974.00005 | -15394.985 | mirror | 5474 | stop, conic, hole of radius 1000 |
| 3 | -4737.915994 | 15394.985 | mirror | 662.5 | conic |
| 4 | infinity | 2500.019428 | air | 137.2 | to the image |
| 5 | infinity |  |  | 52.24 | image |

| surface | K |
|---|---|
| 2 | -1.003683 |
| 3 | -1.644326 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 149583 | mm | 598 | printed | Keck Observatory Technical Note 163 |
| bf | distance from the vertex of the primary mirror (surface 4) to the paraxial image |  | 2500 | mm | 10 | printed | Keck Observatory Technical Note 163 |
| zemax_f | focal length, magnitude, in the image medium |  | 149583 | mm | 150 | zemax | Keck_f13.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 52.241 | mm | 0.522 | zemax | Keck_f13.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Keck_f13.zmx` and
  `prescription_files/Keck_f13.txt`. They were converted by a script.
- Technical Note 163 is not part of the LensLibrary, so the second AI could compare only the values of
  the Zemax file and its report.
- A second AI compared the numbers with the source and found no mistake.
