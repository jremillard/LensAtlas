# Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6

- lens: US5327290A/example-27
- source: US5327290A
- example: Example 27 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 53.3
- f_number: 4.1 to 7.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 3 aspheric surfaces. The focal length is 29 to 53.3 mm at f/4.1 to 7.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by ε = 1 + K.

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 29 | 4.1 | 13.287 | 6.190676 |
| 2 | 39.3 | 5.6 | 8.172 | 17.48335 |
| 3 | 53.3 | 7.6 | 4.4 | 32.80096 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.696 | 3.2 | 1.5834 / 30.23 | element 1, asphere |
| 2 | -46.259 | 1.5 | air | asphere |
| 3 | 42.566 | 8.61 | 1.51728 / 69.68 | element 2 |
| 4 | -11.655 | d4 | air |  |
| 5 | -24.099 | 3 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -17.743 | 5.5 | air |  |
| 7 | -10.8 | 1.044 | 1.8075 / 35.43 | element 4 |
| 8 | -35.152 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.1656 | 1.4925E-04 | 1.2754E-06 | -1.4269E-08 |
| 2 | 0.1927 | 2.5952E-04 | 2.3574E-06 | 1.2146E-08 |
| 5 | -0.38646 | 3.9082E-05 | 1.7456E-07 | 2.5816E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 27 in text.md |
| f_2 | focal length | position 2 | 39.3 | mm | 0.157 | printed | Example 27 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | Example 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not in the table. Surface 4 is used for drawings and ray traces: there
  the light of the field meets best.
- The table was read by an AI from the text of the patent and traced before it was taken.
