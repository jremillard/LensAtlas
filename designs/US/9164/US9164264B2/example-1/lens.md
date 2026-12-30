# Projection zoom lens, 15 elements, 1 to 1.25 mm, f/1.81

- lens: US9164264B2/example-1
- source: US9164264B2
- example: Example 1, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.25
- f_number: 1.81
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection display
apparatus". It has 15 elements with 2 aspheric surfaces. The focal length is 1 to 1.25 mm at f/1.81,
with a half field of 38.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/1.81
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d13 | d15 | d26 | d30 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.81 | 38.4 | 0.675 | 1.296 | 0.325 | 0.47 | 0.025 | -0.0003162309 | 102.194 |
| 2 | 1.15 | not given | not given | 0.471 | 1.171 | 0.522 | 0.258 | 0.368 | -0.0004463484 | 117.524 |
| 3 | 1.25 | not given | not given | 0.375 | 1.114 | 0.656 | 0.105 | 0.539 | 0.0002389062 | 127.743 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.731 | 0.184 | 1.8052 / 25.42 |  |
| 2 | 1.713 | 0.428 | air |  |
| 3 | infinity | 0.255 | 1.491 / 57.58 | asphere |
| 4 | 5.766 | 0.189 | air | asphere |
| 5 | 2.331 | 0.153 | 1.618 / 63.33 |  |
| 6 | 1.356 | 0.806 | air |  |
| 7 | -2.38 | 0.092 | 1.497 / 81.54 |  |
| 8 | 4.188 | d8 | air |  |
| 9 | 22.305 | 0.445 | 1.804 / 46.57 |  |
| 10 | -2.886 | d10 | air |  |
| 11 | 2.856 | 0.716 | 1.5955 / 39.24 |  |
| 12 | -1.606 | 0.1 | 1.8467 / 23.78 |  |
| 13 | -2.495 | d13 | air |  |
| 14 | -2.712 | 0.102 | 1.5174 / 52.43 |  |
| 15 | 2.579 | d15 | air |  |
| 16 | 1.709 | 0.511 | 1.6129 / 37.00 |  |
| 17 | -3.235 | 0.05 | air |  |
| 18 | -9.712 | 0.068 | 1.8061 / 40.92 |  |
| 19 | 1.491 | 0.083 | air |  |
| 20 | 3.173 | 0.254 | 1.6204 / 60.29 |  |
| 21 | -2.927 | 0.196 | air |  |
| 22 | -1.103 | 0.077 | 1.8 / 29.84 |  |
| 23 | 2.271 | 0.466 | 1.497 / 81.54 |  |
| 24 | -1.63 | 0.168 | air |  |
| 25 | 7.524 | 0.537 | 1.497 / 81.54 |  |
| 26 | -1.748 | d26 | air |  |
| 27 | 4.37 | 0.272 | 1.7432 / 49.34 |  |
| 28 | -12.74 | 0.936 | air |  |
| 29 | infinity | 1.528 | 1.5163 / 64.14 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.535E-02 | 3.3681E-01 | -1.15E-01 | -1.2621E-01 | 7.248E-02 | 7.14E-02 | -4.014E-02 | -3.523E-02 | 3.28E-02 | -7.51E-03 |
| 4 | 1.84986 | -6.234E-02 | 2.7947E-01 | 4.947E-02 | -3.5437E-01 | 2.2443E-01 | 3.981E-02 | -4.125E-02 | -2.801E-02 | 1.561E-02 | -1.03E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.15 | mm | 0.0046 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.25 | mm | 0.005 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 1.81 is printed in the text behind the table, not for which position; it is taken for
  the first one, whose field is named with it.
- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
