# Zoom lens for an instant camera, 84-217 mm, F/10

- lens: US5485313A/table-10
- source: US5485313A
- example: Table 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 4
- object: infinity
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for instant photography by Polaroid, from the patent "Zoom lens systems". Instant film
is large, so the picture is large too and the lens has a long distance to the film. It has three
groups: the first spreads the light, the second collects it, and the last spreads it again. Some
lenses are plastic with aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, see the notes.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | bf |
|---|---|---|---|---|---|---|
| 1 | 84.0001 | 10 | 29.3 | 56.512 | 2.98 | 150.01 |
| 2 | 120.001 | 10 | 20 | 30.802 | 5.516 | 150.011 |
| 3 | 180.007 | 10 | 13 | 8.902 | 10.179 | 150.016 |
| 4 | 217.017 | 10 | 11 | 0.166 | 13.774 | 150.022 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.6505 | 2 | LAK9 |  |
| 2 | 24.963 | 8.45088 | air |  |
| 3 | -273.0997 | 2 | SK5 |  |
| 4 | 48.1838 | 0.01338 | air |  |
| 5 | 36.2373 | 4.33358 | 1.633 / 36.5 |  |
| 6 | 77.9128 | d6 | air |  |
| 7 | 49.9913 | 1.5 | ACRYLIC | asphere |
| 8 | -1491.0411 | 0 | air |  |
| 9 | 27.8996 | 9 | FK5 |  |
| 10 | -19.9804 | 1 | 1.765 / 26.8 |  |
| 11 | -26.929 | d11 | air |  |
| 12 | -301.1807 | 1.20072 | 1.657 / 57.2 |  |
| 13 | 20.2215 | bf | air |  |

Index at 546.1 nm: LAK9 1.69401, SK5 1.59142, ACRYLIC 1.49354, FK5 1.48914. The others are index /
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | -2 | -1.3501E-05 | -3.6849E-08 | 1.4171E-10 | -1.1897E-13 | -5.54E-15 | 1.3771E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 84.0001 | mm | 0.1680002 | printed | Table 10 |
| f_2 | focal length | position 2 | 120.001 | mm | 0.240002 | printed | Table 10 |
| f_3 | focal length | position 3 | 180.007 | mm | 0.360014 | printed | Table 10 |
| f_4 | focal length | position 4 | 217.017 | mm | 0.434034 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- Stop: the patent prints no distance for it. The text says that it is fixed at the image end of the
  lens, behind or in the last group. The last surface is used here.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
