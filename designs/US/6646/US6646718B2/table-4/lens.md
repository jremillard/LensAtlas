# Lithography lens for 193 nm, NA 0.85, table 4

- lens: US6646718B2/table-4
- source: US6646718B2
- example: Table 4, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.85
- wavelength_um: 0.193304
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 193 nm, by Carl Zeiss,
from the patent "Projection objective having adjacently mounted aspheric lens surfaces". Pairs of
aspheric surfaces face each other, which allows a high numerical aperture at a short length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium 0.999982.
- Stop: surface 44.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 0.999982 |  |
| 2 | 1072.135967906 | 17.638366552 | 1.56028895 | asphere |
| 3 | -274.850778792 | 10.038841436 | 0.999712 |  |
| 4 | -195.160258125 | 9.677862773 | 1.56028895 |  |
| 5 | -159.034954419 | 15.411706951 | 0.999712 |  |
| 6 | -409.040910955 | 11.634800854 | 1.56028895 |  |
| 7 | -184.929247238 | 18.878098976 | 0.999712 |  |
| 8 | -86.928681017 | 9 | 1.56028895 |  |
| 9 | -81.00368287 | 3.559685814 | 0.999712 | asphere |
| 10 | -105.05579511 | 6 | 1.56028895 | asphere |
| 11 | -237.059668556 | 7.135710642 | 0.999712 |  |
| 12 | -170.39090214 | 6 | 1.56028895 |  |
| 13 | 179.61797831 | 40.187039625 | 0.999712 |  |
| 14 | -108.910057 | 6 | 1.56028895 |  |
| 15 | 10000 | 23.032466424 | 0.999712 | asphere |
| 16 | -482.423484275 | 35.657870541 | 1.56028895 |  |
| 17 | -166.024534852 | 0.712083613 | 0.999712 |  |
| 18 | -5301.825985682 | 59.18413483 | 1.56028895 | asphere |
| 19 | -219.603781546 | 1.964238192 | 0.999712 |  |
| 20 | -407.514819861 | 25 | 1.56028895 |  |
| 21 | -275.650807138 | 2.073256156 | 0.999712 |  |
| 22 | 812.48227888 | 41.728126549 | 1.56028895 |  |
| 23 | 2085.321083022 | 11.8675128 | 0.999712 |  |
| 24 | 1989.395979432 | 66.18972099 | 1.56028895 |  |
| 25 | -336.825131023 | 2.208063283 | 0.999712 |  |
| 26 | 161.751335222 | 66.140524993 | 1.56028895 |  |
| 27 | -7743.125302019 | 0.732008617 | 0.999712 | asphere |
| 28 | 2700.83005867 | 8 | 1.56028895 |  |
| 29 | 175.482298866 | 18.681794864 | 0.999712 |  |
| 30 | 330.47917688 | 8 | 1.56028895 |  |
| 31 | 215.492418517 | 37.734500801 | 0.999712 |  |
| 32 | -263.077268094 | 6 | 1.56028895 |  |
| 33 | 119.453498304 | 66.40632457 | 0.999712 | asphere |
| 34 | -126.431526615 | 6 | 1.56028895 |  |
| 35 | 1627.715124622 | 24.17853208 | 0.999712 |  |
| 36 | -517.066851877 | 30.987035837 | 1.56028895 |  |
| 37 | -242.666474401 | 0.7 | 0.999712 |  |
| 38 | -737.673536297 | 30.292644418 | 1.56028895 |  |
| 39 | -270.92575034 | 0.7 | 0.999712 |  |
| 40 | -1051.979110054 | 27.301344542 | 1.56028895 |  |
| 41 | -363.545320262 | 0.711035404 | 0.999712 |  |
| 42 | 914.456821676 | 50.497126159 | 1.56028895 |  |
| 43 | -500.74100116 | 10 | 0.999712 |  |
| 44 | infinity | -5 | 0.999712 | stop |
| 45 | 353.826401507 | 22.748234242 | 1.56028895 | asphere |
| 46 | 529.864238 | 1.376970242 | 0.999712 |  |
| 47 | 422.7186814 | 57.709521396 | 1.56028895 |  |
| 48 | -733.506899438 | 37.321473463 | 0.999712 |  |
| 49 | -261.264462802 | 15 | 1.56028895 |  |
| 50 | -292.145870649 | 18.942285163 | 0.999712 | asphere |
| 51 | -225.638240671 | 19.098948274 | 1.56028895 | asphere |
| 52 | -230.537827019 | 0.7 | 0.999712 |  |
| 53 | 246.284141218 | 23.038665896 | 1.56028895 |  |
| 54 | 400.381469987 | 0.704537226 | 0.999712 |  |
| 55 | 131.458744675 | 28.653621426 | 1.56028895 |  |
| 56 | 200.500973816 | 0.708148286 | 0.999712 |  |
| 57 | 139.428371855 | 36.540725215 | 1.56028895 |  |
| 58 | 1188.104646109 | 8.107454155 | 0.999712 | asphere |
| 59 | infinity | 25.934594077 | 1.50143563 |  |
| 60 | infinity | 5 | 0.999982 |  |
| 61 | infinity | 25 | 1.50143563 |  |
| 62 | infinity | 10 | 0.999982 |  |

The number in the material column is the index at 193.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 7.64628377E-08 | 6.87967706E-13 | 6.32367166E-17 | 4.65534082E-20 | -1.74760583E-23 | 3.25143184E-27 | -2.97366674E-31 |
| 9 | -1.3306 | -2.46704917E-07 | 1.00943626E-11 | -6.8833844E-15 | 1.00927351E-18 | -1.37371749E-22 | 9.9473248E-27 | -6.46127195E-31 |
| 10 | -1.1682 | 8.44108642E-08 | 6.67934072E-12 | -5.16053049E-15 | 8.51835178E-19 | -9.375257E-23 | 3.80738193E-27 | -7.58518933E-35 |
| 15 | 0 | 8.18369639E-08 | -9.75131236E-12 | 3.85197305E-16 | 1.05024918E-20 | -3.84907914E-24 | 3.28329458E-28 | -1.16692413E-32 |
| 18 | 0 | 4.21547093E-09 | -2.05810358E-13 | -2.19266732E-18 | -7.83959176E-23 | 6.55613544E-27 | -7.33103571E-32 | -2.15461419E-36 |
| 27 | 0 | 1.39800416E-08 | -1.9150519E-13 | -1.26782008E-17 | 9.937782E-22 | -5.55824342E-26 | 1.8523075E-30 | -2.83026055E-35 |
| 33 | 0 | -1.87949694E-08 | -4.87119675E-12 | -5.90009367E-17 | -5.7674953E-21 | -3.07189672E-25 | 4.51160541E-29 | -5.02037364E-33 |
| 45 | -0.0073 | 1.63581145E-10 | -7.80915457E-15 | 6.72460331E-21 | 5.33479719E-25 | 2.82144185E-28 | -6.16219372E-33 | 2.37157562E-37 |
| 50 | 0 | 1.28367898E-10 | -1.18938455E-14 | -1.84714219E-19 | 4.28587779E-23 | -1.39213579E-27 | 2.04883718E-32 | -3.36201584E-37 |
| 51 | 0 | -2.31584329E-10 | 2.47013162E-14 | 1.13928751E-18 | -1.24997826E-23 | -9.59653919E-28 | 1.46403755E-32 | -1.23684921E-37 |
| 58 | 0 | 2.79193914E-08 | 5.72325985E-13 | -1.69156262E-16 | 1.45062961E-20 | -7.24157687E-25 | 1.59130857E-29 | 9.07975701E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Field: 8 mm x 26 mm on the wafer. Half the diagonal is 13.6 mm.
- Stop: the text puts the diaphragm in this group of lenses. The table does not mark it. Surface 44
  is the only plane there without glass, so it is taken.
- Some spaces are filled with helium or thin air, with an index a little below that of normal air.
  The material column gives the index.
- With NA 0.85 the path difference on the axis is 0.015 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
