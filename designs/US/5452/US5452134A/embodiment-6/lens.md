# Zoom lens, 6 elements, 36 to 77.6 mm, f/4.1 to 5.74

- lens: US5452134A/embodiment-6
- source: US5452134A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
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
elements with spherical surfaces only. The focal length is 36 to 77.6 mm at f/4.1 to 5.74, with a
half field of 31.85 to 15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 31.85 | 30.44534 | 48.932475 |
| 2 | 77.6 | 5.74 | 15 | 4.24967 | 80.694588 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.8811 | 1.6 | 1.796681 / 45.37 | element 1 |
| 2 | 18.0272 | 7.1307 | air |  |
| 3 | 24.0548 | 2.65 | 1.860741 / 23.01 | element 2 |
| 4 | 33.8315 | d4 | air |  |
| 5 | 25.4902 | 3.65 | 1.5168 / 64.1 | element 3 |
| 6 | -72.8555 | 0.1 | air |  |
| 7 | 20.4526 | 3.8 | 1.56384 / 60.69 | element 4 |
| 8 | 909.5865 | 0.65 | air |  |
| 9 | -66.7942 | 6.5 | 1.80384 / 33.89 | element 5 |
| 10 | 17.6263 | 1.8 | air |  |
| 11 | -506.0917 | 2.2 | 1.67003 / 47.07 | element 6 |
| 12 | -28.8896 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.9323 | mm | 0.196 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.9323 | mm | 0.196 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 80.6946). The
  patent means something else, or the number was misread.
