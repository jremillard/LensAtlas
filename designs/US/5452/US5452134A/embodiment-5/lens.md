# Zoom lens, 7 elements, 36 to 77.8 mm, f/4.1 to 5.75

- lens: US5452134A/embodiment-5
- source: US5452134A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 77.8
- f_number: 4.1 to 5.75
- half_field_deg: 32.25 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 7
elements and one aspheric surface. The focal length is 36 to 77.8 mm at f/4.1 to 5.75, with a half
field of 32.25 to 15.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 32.25 | 29.25441 | 48.90437 |
| 2 | 77.8 | 5.75 | 15.5 | 3.00037 | 80.82031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.1176 | 1.6 | 1.796681 / 45.37 | element 1 |
| 2 | 19.0548 | 7.0156 | air | asphere |
| 3 | 27.331 | 2.5 | 1.860741 / 23.01 | element 2 |
| 4 | 44.3481 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 45.8539 | 2 | 1.5168 / 64.1 | element 3 |
| 7 | 1876.9512 | 0.1 | air |  |
| 8 | 28.1454 | 2.5 | 1.622801 / 57.03 | element 4 |
| 9 | 88.0612 | 0.1 | air |  |
| 10 | 23.2854 | 5 | 1.60311 / 60.64 | element 5 |
| 11 | -43.8658 | 5.5 | 1.80384 / 33.89 | element 6 |
| 12 | 16.6905 | 1.8308 | air |  |
| 13 | -171.2797 | 2.3 | 1.79631 / 40.9 | element 7 |
| 14 | -33.8193 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.8058E-06 | 3.2117E-09 | -1.1196E-10 | 8.1852E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 77.8 | mm | 0.311 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.90393 | mm | 0.196 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.81916 | mm | 0.323 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.4 in front of the third lens. It is a surface of its own here, so d4 is
  0.4 smaller than in the patent.
- The patent also prints spaces for a medium position without its focal length: d4 = 15.97216, back
  focus 59.59326. They give a focal length of 50.0 mm.
