# Zoom lens, 7 elements, 68.2 to 36 mm, f/4.1

- lens: US4560253A/embodiment-2
- source: US4560253A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68.2 to 36
- f_number: 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and one aspheric surface. The focal length is 68.2 to 36 mm at f/4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 |
|---|---|---|---|---|---|
| 1 | 68.2 | 4.1 | not given | 0.8 | 59.462564 |
| 2 | 50 | 4.1 | not given | 17.2 | 49.429016 |
| 3 | 36 | 4.1 | not given | 41.1 | 41.709303 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.705 | 2 | 1.744 / 44.93 | element 1 |
| 2 | 23.754 | 5.7 | air |  |
| 3 | 32.8 | 4.3 | 1.71736 / 29.42 | element 2 |
| 4 | 86.956 | 0.15 | 1.52 / 51.06 | element 3 |
| 5 | 70.502 | d5 | air | asphere |
| 6 | 35.91 | 3 | 1.67 / 57.07 | element 4 |
| 7 | -210.68 | 0.15 | air |  |
| 8 | 23.426 | 2.8 | 1.67 / 57.07 | element 5 |
| 9 | 88.401 | 4.191 | air |  |
| 10 | -109.921 | 4.067 | 1.75 / 25.14 | element 6 |
| 11 | 18.693 | 4.6 | air |  |
| 12 | 892.777 | 2.8 | 1.6727 / 32.22 | element 7 |
| 13 | -33.382 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -3.2454086E-06 | -1.6458645E-09 | -1.2334671E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed total length l = 94.0 at the first position is the length of the lens and the image
  distance.
- Surface 5 is an asphere. It is the free face of a thin layer (0.15 mm) on the glass lens 2. The
  coefficients B, C and D are those of y^4, y^6 and y^8.
