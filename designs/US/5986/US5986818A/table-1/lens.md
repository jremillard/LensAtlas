# Compact camera zoom of three lenses with one gradient-index lens, 36.3 to 67.4 mm

- lens: US5986818A/table-1
- source: US5986818A
- example: Table 1 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.3 to 67.4
- f_number: 4.1 to 7.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a compact camera with only three lenses. The front group is a single
thick lens of gradient-index glass. Its faces are ground as spheres, and a very thin layer of resin
on each one gives them their aspheric shape.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ in the material, where r is the distance from the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 36.3 | 4.1 | 14.223 | 9.399 |
| 2 | 49.4 | 5.6 | 9.748 | 21.745 |
| 3 | 67.4 | 7.6 | 6.414 | 38.807 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -190.027 | 0.01 | 1.51400 / 42.83 | resin layer, 0.01 mm thick, asphere |
| 2 | -190.027 | 12.756 | gradient | element 1, gradient-index lens |
| 3 | -14.674 | 0.01 | 1.51400 / 42.83 | resin layer, 0.01 mm thick |
| 4 | -14.674 | d4 | air | asphere |
| 5 | -31.828 | 3.35 | 1.58340 / 30.23 | element 2, asphere |
| 6 | -22.124 | 4.45 | air |  |
| 7 | -10.085 | 1 | 1.74400 / 44.93 | element 3 |
| 8 | -33.247 | d8 | air | to the image |

Materials are index / Abbe number, and the gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.8941E-04 | -1.9512E-07 | -8.7686E-09 | -2.2185E-10 | 7.6907E-12 | 0 | 0 |
| 4 | 0 | 9.2862E-05 | 1.2243E-06 | -6.9016E-08 | 1.2567E-09 | -3.837E-12 | 0 | 0 |
| 5 | 0 | 9.2881E-05 | -1.8053E-06 | 1.0221E-07 | -2.3353E-09 | 3.098E-11 | -2.2337E-13 | 7.0534E-16 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 5.1100499E-04 | -8.4723594E-06 |
| 1 | 0.6563 | 1.76781 | 5.0226358E-04 | -8.47E-06 |
| 1 | 0.4861 | 1.78333 | 5.3287162E-04 | -8.47E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.15 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 49.4 | mm | 0.15 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 67.4 | mm | 0.15 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated focal lengths: 36.35, 49.40 and 67.43 mm. Light from the axis up to the edge of the
  opening meets within 0.07 mm at the first position and within 0.25 mm at the last one.
- The thickness of the resin layers is printed as 0.010 mm at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
