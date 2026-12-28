# Microscope objective, 9 elements, 4.51882 mm, f/0.753 (Kidger2004)

- lens: LensLibrary/Kidger2004
- source: LensLibrary
- example: LensLibrary design Kidger2004
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51882
- f_number: 0.753
- half_field_deg: 2
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A microscope objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter 6.
- Fields, field angle in deg, in y: 0, 1.4, 2.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 18, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 1.3 | air | 3.542 |  |
| 2 | 17.35664 | 2.60396 | FK51 | 3.484 |  |
| 3 | -21.74533 | 0.2 | air | 3.304 |  |
| 4 | 5.97609 | 2.63782 | LLF1 | 3.029 |  |
| 5 | 3.06343 | 1.83096 | air | 2.125 |  |
| 6 | -3.01507 | 3.90374 | SF5 | 2.12 |  |
| 7 | 18.74531 | 2.93552 | FK51 | 3.847 |  |
| 8 | -5.87789 | 0.2 | air | 4.184 |  |
| 9 | 59.18729 | 0.7 | N-KZFS4 | 4.6 |  |
| 10 | 8.38842 | 2.52456 | FK54 | 4.777 |  |
| 11 | -17.32874 | 0.2 | air | 4.845 | stop |
| 12 | 12.83435 | 1.95758 | FK54 | 5.166 |  |
| 13 | -30.45877 | 0.2 | air | 5.155 |  |
| 14 | 10.76567 | 1.95157 | FK51 | 4.941 |  |
| 15 | -26.59881 | 0.2 | air | 4.868 |  |
| 16 | 4.31068 | 2.15003 | N-SK11 | 3.57 |  |
| 17 | 6.00286 | 3.806186108 | air | 2.84 | to the image |
| 18 | infinity |  |  | 0.1595 | image |

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| FK51 | 1.4905574 | 1.4865611 | 1.4847971 |
| LLF1 | 1.5565468 | 1.5481401 | 1.5445657 |
| SF5 | 1.6874953 | 1.6726975 | 1.6666105 |
| N-KZFS4 | 1.6230023 | 1.6133602 | 1.609217 |
| FK54 | 1.4403373 | 1.437 | 1.4355194 |
| N-SK11 | 1.5702842 | 1.5638397 | 1.5610103 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 4.518818 | mm | 0.00452 | zemax | Kidger2004.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 3.805042 | mm | 0.00381 | zemax | Kidger2004.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.15947185 | mm | 0.00159 | zemax | Kidger2004.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Kidger2004.zmx` and
  `prescription_files/Kidger2004.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
