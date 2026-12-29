# Zoom lens, 6 elements, 36 to 77.6 mm, f/4.1 to 5.74

- lens: US5452134A/embodiment-6
- source: US5452134A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 4.1 to 5.74
- half_field_deg: 31.85 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 6
elements and one aspheric surface. The focal length is 36 to 77.6 mm at f/4.1 to 5.74, with a half
field of 31.85 to 15 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 31.85 | 30.04534 | 48.93247 |
| 2 | 77.6 | 5.74 | 15 | 3.84967 | 80.69459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.8811 | 1.6 | 1.796681 / 45.37 | element 1 |
| 2 | 18.0272 | 7.1307 | air | asphere |
| 3 | 24.0548 | 2.65 | 1.860741 / 23.01 | element 2 |
| 4 | 33.8315 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 25.4902 | 3.65 | 1.5168 / 64.1 | element 3 |
| 7 | -72.8555 | 0.1 | air |  |
| 8 | 20.4526 | 3.8 | 1.56384 / 60.69 | element 4 |
| 9 | 909.5865 | 0.65 | air |  |
| 10 | -66.7942 | 6.5 | 1.80384 / 33.89 | element 5 |
| 11 | 17.6263 | 1.8 | air |  |
| 12 | -506.0917 | 2.2 | 1.67003 / 47.07 | element 6 |
| 13 | -28.8896 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.7942E-06 | -1.1198E-08 | -2.6899E-12 | -4.1236E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.9323 | mm | 0.196 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.69391 | mm | 0.323 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.4 in front of the third lens. It is a surface of its own here, so d4 is
  0.4 smaller than in the patent.
- The patent also prints spaces for a medium position without its focal length: d4 = 16.76314, back
  focus 59.62137. They give a focal length of 50.0 mm.
