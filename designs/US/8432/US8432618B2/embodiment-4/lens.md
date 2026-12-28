# Zoom lens, 11 elements, 4.75 to 82.712 mm, f/2.93 to 4.68

- lens: US8432618B2/embodiment-4
- source: US8432618B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 82.712
- f_number: 2.93 to 4.68
- half_field_deg: 38.81 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.75 to 82.712 mm at f/2.93 to 4.68,
with a half field of 38.81 to 2.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.92538 | 38.8123 | 0.6 | 28.4388 | 5.5127 | 5.7566 | 0.915401 |
| 2 | 30.0037 | 3.79111 | 6.8502 | 21.4842 | 4.4953 | 6.3659 | 13.5544 | 0.894113 |
| 3 | 82.7116 | 4.68441 | 2.4719 | 29.6706 | 2.1 | 20.5383 | 3.8548 | 0.889164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.61903 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 33.97817 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -419.228 | 0.15 | air |  |
| 4 | 29.06281 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 71.02901 | d5 | air |  |
| 6 | 196.8307 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 7.37979 | 4 | air | asphere |
| 8 | -32.15681 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 14.08029 | 0.8624 | air |  |
| 10 | 14.69836 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | 269.3819 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.33147 | 2 | 1.497 / 81.6 | element 7 |
| 14 | 108.6357 | 2.6 | air |  |
| 15 | 13.05271 | 1.7 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -10.76513 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | 9.64478 | d17 | air |  |
| 18 | 16.26487 | 2.9 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -13.78007 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -52.86986 | d20 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.87746E-05 | -3.0682E-07 | -5.84784E-09 | 4.01084E-11 |
| 7 | 0 | 5.80741E-05 | -2.07929E-06 | 2.10065E-07 | -4.58775E-09 |
| 15 | 0 | -5.65776E-04 | -1.2432E-05 | -8.87354E-07 | 4.47878E-09 |
| 18 | 0 | -1.847E-05 | 1.80779E-06 | -2.90134E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91554 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8123 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 30.0037 | mm | 0.12 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.89425 | mm | 0.015 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 82.7116 | mm | 0.331 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89029 | mm | 0.0414 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
