# Lens with several focus positions, 11 elements, 36 to 37.11 mm, f/3.6 to 4

- lens: US6490101B2/embodiment-2
- source: US6490101B2
- example: Embodiment 2 (table 2) in text.md
- type: lens with several focus positions
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 36 to 37.11
- f_number: 3.6 to 4
- half_field_deg: 44.8
- magnification: 0 to -0.2
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with several focus positions by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent
"Wide-angle lens system". It has 11 elements and 2 aspheric surfaces. The focal length is 36 to
37.11 mm at f/3.6 to 4, with a half field of 44.8 degrees. It is used at a magnification of 0 to
-0.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d12 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 44.8 | infinity | 0 | 11.587 | 57.80018 |
| 2 | 36.13 | 3.65 | 44.8 | 1436.048 | -0.025 | 10.619 | 58.76861 |
| 3 | 37.11 | 4 | 44.8 | 178.3212 | -0.2 | 3.613 | 65.77411 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.872 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 22.752 | 9.124 | air |  |
| 3 | 49.667 | 2 | 1.72916 / 54.7 | element 2 |
| 4 | 24.42 | 0.4 | 1.527 / 43.7 | element 3 |
| 5 | 20.123 | 12.359 | air | asphere |
| 6 | 55.753 | 5.617 | 1.7552 / 27.5 | element 4 |
| 7 | -451.787 | 1.938 | air |  |
| 8 | -109.206 | 9.637 | 1.51454 / 54.7 | element 5 |
| 9 | -23.786 | 1.529 | 1.804 / 46.6 | element 6 |
| 10 | -288.733 | 0.612 | air |  |
| 11 | -219.543 | 8.696 | 1.51823 / 59 | element 7 |
| 12 | -29.006 | d12 | air |  |
| 13 | 36.089 | 7 | 1.48749 / 70.2 | element 8 |
| 14 | -61.299 | 1.5 | 1.84666 / 23.8 | element 9 |
| 15 | -129.668 | 8.939 | air |  |
| 16 | infinity | 13.27 | air | stop |
| 17 | 209.027 | 1.3 | 1.80518 / 25.4 | element 10 |
| 18 | 55.163 | 0.571 | air |  |
| 19 | 115.405 | 2.92 | 1.58636 / 60.9 | element 11 |
| 20 | -88.669 | d20 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 2.629E-06 | -6.085E-09 | -5.376E-12 | -1.712E-14 |
| 20 | 0 | 7.477E-06 | 8.373E-09 | 2.271E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 2 (table 2) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 57.8 | mm | 0.216 | printed | Embodiment 2 (table 2) in text.md |
| f_2 | focal length | position 2 | 36.13 | mm | 0.145 | printed | Embodiment 2 (table 2) in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 58.77 | mm | 0.23 | printed | Embodiment 2 (table 2) in text.md |
| f_3 | focal length | position 3 | 37.11 | mm | 0.148 | printed | Embodiment 2 (table 2) in text.md |
| bf_3 | paraxial image from the last surface | position 3 | 65.77 | mm | 0.23 | printed | Embodiment 2 (table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints "W = 44.8" without explaining it. It is the half field: the text names a half
  angle of view of about 44 degrees.
- The patent prints the magnification 0, -0.025, -0.2 but no object distance. The object distance
  and the last thickness are calculated from it. The printed focal lengths are those for an object
  at infinity.
- The powers of ten of the aspheric terms stand in lines of their own in the text and were put back
  to their numbers. The diaphragm is surface 16 here, so the surfaces 16 to 19 of the patent are 17
  to 20.
- The table was read by an AI from the text of the patent and traced before it was taken.
