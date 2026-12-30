# Zoom lens, 11 elements, 28.96 to 77.29 mm, f/3.3 to 5.8

- lens: US5991091A/example-3
- source: US5991091A
- example: Example 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.96 to 77.29
- f_number: 3.3 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having vibration compensating
function". It has 11 elements and 1 aspheric surface. The focal length is 28.96 to 77.29 mm at f/3.3
to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d15 | d18 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.96 | 3.3 | 33.12 | 0.5 | 0.5 | 3 | 38.19503 |
| 2 | 50 | not given | 11.58 | 0.5 | 5.92 | 15.16 | 38.21796 |
| 3 | 77.29 | 5.8 | 1.11 | 0.5 | 20.9 | 23 | 38.247 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.17 | 4.17 | 1.51633 / 64.2 | element 1 |
| 2 | -2117.13 | 0.2 | air |  |
| 3 | 103.76 | 1.5 | 1.8061 / 41 | element 2 |
| 4 | 20.14 | 8.75 | air |  |
| 5 | -266.51 | 1.3 | 1.713 / 53.8 | element 3 |
| 6 | 43.7 | 0.2 | air |  |
| 7 | 30.26 | 5.17 | 1.76182 / 26.5 | element 4 |
| 8 | 218.91 | d8 | air |  |
| 9 | 32.16 | 3 | 1.7725 / 49.6 | element 5 |
| 10 | -4632.05 | 0.2 | air |  |
| 11 | 15.67 | 3.5 | 1.8061 / 41 | element 6 |
| 12 | 31.54 | 1.3 | air |  |
| 13 | 54.37 | 1.74 | 1.80518 / 25.4 | element 7 |
| 14 | 12.3 | 3.5 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 63.66 | 3.4 | 1.60562 / 43.7 | element 8 |
| 17 | -23.04 | 1.65 | 1.76182 / 26.5 | element 9 |
| 18 | -54 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -36.17 | 1.3 | 1.834 / 37.2 | element 10, asphere |
| 21 | 220.37 | 5.96 | 1.60342 / 38 | element 11 |
| 22 | -24.12 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -6.408E-06 | 3.942E-09 | -5.969E-11 | 1.461E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.96 | mm | 0.116 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 77.29 | mm | 0.309 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the exponents of the aspheric terms are missing in the text ("8.395D 06"). They
  are put back: with them the light comes to a focus at all three positions.
- Surface 19 is a second stop that only cuts stray light.
- The table marks surface 14 as aspheric and the list of terms names surface 20. Surface 20 is
  right: on surface 14 the same terms blur the image ten times more.
- The table was read by an AI from the text of the patent and traced before it was taken.
