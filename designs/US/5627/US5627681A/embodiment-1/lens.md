# Projection zoom lens with a Fresnel lens, 104 to 163 mm, f/3.25 to 4.33

- lens: US5627681A/embodiment-1
- source: US5627681A
- example: Embodiment in text.md
- type: projection zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.9458 to 163.0009
- f_number: 3.25 to 4.33
- half_field_deg: 27.8843 to 18.9542
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projection television by the Industrial Technology Research Institute in Taiwan. The
last element, close to the picture panel, is a flat plastic Fresnel lens. It stays in place while
the three groups in front of it move.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 103.9458 | 3.25 | 27.8843 | 29.28898 | 1.01671 | 62.62536 | 10.6959 |
| 2 | 130.11 | not given | not given | 11.92644 | 1.71068 | 80.01553 | 10.31434 |
| 3 | 163.0009 | 4.33 | 18.9542 | 1.41862 | 2.16345 | 102.58417 | 3.952817 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -449.52243 | 4 | 1.74106 / 45 | element 1 |
| 2 | 64.93259 | 7.010745 | air |  |
| 3 | 791.82499 | 5.822189 | 1.742862 / 44.8 | element 2 |
| 4 | 209.08832 | 2.442789 | air |  |
| 5 | 89.63345 | 5.64497 | 1.718216 / 29.3 | element 3 |
| 6 | 672.85307 | d6 | air |  |
| 7 | 86.66644 | 6.1 | 1.71742 / 46.9 | element 4 |
| 8 | -226.71036 | 0.296025 | air |  |
| 9 | 53.2327 | 13.499513 | 1.487701 / 70.3 | element 5 |
| 10 | -114.15475 | 3 | 1.740199 / 29.3 | element 6 |
| 11 | 133.34274 | 5.607067 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 165.47226 | 3.725753 | 1.722213 / 35.5 | element 7 |
| 14 | 70.27022 | 22.672875 | air |  |
| 15 | 150.32043 | 9.804426 | 1.515172 / 56.8 | element 8 |
| 16 | -99.53541 | 16.422099 | air |  |
| 17 | -36.56901 | 5.760321 | 1.744 / 44.7 | element 9 |
| 18 | -57.93851 | d18 | air |  |
| 19 | infinity | 2.1 | 1.492 / 58.4 | element 10 |
| 20 | -53.24746 | d20 | air | Fresnel surface, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | -20.839 | -5.6649E-06 | 3.4747E-09 | -1.0216E-12 | 1.5897E-16 | -1.2098E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.9458 | mm | 0.416 | printed | Embodiment in text.md |
| f_3 | focal length | position 3 | 163.0009 | mm | 0.652 | printed | Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Fresnel surface is flat: light meets it at the vertex plane and is bent as if it had the slope
  of the curve at that height.
- The table prints the terms of the Fresnel surface as C1 and C3 to C7 without saying what they are.
  They are taken as K, A4, A6, A8, A10 and A12. With them, and with the stop at the flat surface 12,
  the picture is flat and free of distortion to about 1 percent over the whole field at both ends;
  other readings fail by far.
- C8 = 0.3 mm is the width of the grooves.
- The table prints 8.1 mm behind the last surface. For an object at infinity the focus lies 10.7,
  10.3 and 4.0 mm behind it at the three positions, so the patent must refocus the lens. The printed
  distance is not in the expected results.
- The Abbe number of surface 17 is printed as 447, without its decimal point: 44.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
