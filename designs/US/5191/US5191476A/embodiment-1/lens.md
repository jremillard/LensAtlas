# Zoom lens, 14 elements, 36 to 102 mm, f/2.9

- lens: US5191476A/embodiment-1
- source: US5191476A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 14
elements and 2 aspheric surfaces. The focal length is 36 to 102 mm at f/2.9. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.9 | not given | 3.4087 | 20.1182 | 13.2124 | 44.962006 |
| 2 | 59.9999 | 2.9 | not given | 18.5718 | 13.6283 | 7.0392 | 53.727721 |
| 3 | 102.0002 | 2.9 | not given | 31.7962 | 7.5055 | 3.8684 | 59.966818 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.768 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 73.483 | 12.4 | 1.5186 / 70 | element 2 |
| 3 | -280.849 | 0.1 | air |  |
| 4 | 45.375 | 9 | 1.56384 / 60.7 | element 3 |
| 5 | 124.562 | d5 | air |  |
| 6 | 418.949 | 2 | 1.7481 / 52.3 | element 4 |
| 7 | 18.477 | 5.55 | air | asphere |
| 8 | -51.766 | 2 | 1.84042 / 43.4 | element 5 |
| 9 | 76.133 | 0.35 | air |  |
| 10 | 33.856 | 9 | 1.73038 / 25.5 | element 6 |
| 11 | -15.704 | 1.7 | 1.90265 / 35.7 | element 7 |
| 12 | -443.341 | d12 | air |  |
| 13 | 126.681 | 4 | 1.4645 / 65.8 | element 8 |
| 14 | -97.873 | 0.2 | air |  |
| 15 | 46.279 | 11 | 1.51823 / 58.9 | element 9 |
| 16 | -26.974 | 2 | 1.86074 / 23 | element 10 |
| 17 | -70.75 | d17 | air |  |
| 18 | 59.247 | 6.5 | 1.79631 / 40.9 | element 11 |
| 19 | -76.39 | 0.15 | air |  |
| 20 | 30.786 | 3.9 | 1.56883 / 56 | element 12 |
| 21 | 66.406 | 3.35 | air |  |
| 22 | -102.3 | 1.85 | 1.80384 / 33.9 | element 13 |
| 23 | 29.128 | 4.3 | air |  |
| 24 | -124.935 | 3.6 | 1.51823 / 58.9 | element 14, asphere |
| 25 | -45.97 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.729E-06 | -4.735E-08 | 3.062E-10 | -2.365E-12 |
| 24 | 0 | -9.195E-06 | -2.412E-08 | 1.272E-10 | -4.185E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.9643 | mm | 0.18 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 59.9999 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.7309 | mm | 0.215 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.0002 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.971 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 7, A6. The table of this example prints 4.735E-08. The patent prints
  the same digits in another place as -4.735E-08. With that the blur on the axis is about 7 times
  smaller, and over the field about 6 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the F-number is from the text ("the F number amounts to as great as 2.9"), not from the
  lens table.
- Stop: the text puts the aperture stop on the object side of the third lens group. It does not say
  at what distance, so surface 13 next to it is used.
