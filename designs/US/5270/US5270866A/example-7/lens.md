# Zoom lens, 8 elements, 36.8 to 101.7 mm, f/2.8 to 6.7

- lens: US5270866A/example-7
- source: US5270866A
- example: Example 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.8 to 101.7
- f_number: 2.8 to 6.7
- half_field_deg: 30.5 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 36.8 to 101.7 mm at f/2.8 to 6.7, with a half field of 30.5
to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent also gives a term in r² (A2) for some surfaces, which changes the focal length: it
  counts in all focal lengths.
- The patent marks the even terms with A, B, C and the odd ones (r³, r⁵, r⁷ and r⁹) with A', B', C',
  D' (examples 7 to 14), or with a and b (examples 15 to 17). The formula itself is only a picture
  in the text; this order gives the printed focal lengths.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.8 | 2.8 | 30.5 | 18.8 | 12.42 | 10.94433 |
| 2 | 74.6 | not given | not given | 1.56 | 7.72 | 34.14226 |
| 3 | 101.7 | 6.7 | 12 | 0.39 | 2.63 | 59.2493 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -105.5 | 1.97 | 1.72 / 50.2 | element 1 |
| 2 | 32.25 | 0.56 | air |  |
| 3 | 22.77 | 3.11 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 39.83 | d4 | air |  |
| 5 | 41.72 | 3.2 | 1.57135 / 53 | element 3 |
| 6 | -58.47 | 0.2 | air |  |
| 7 | 17.08 | 3.29 | 1.57135 / 53 | element 4 |
| 8 | 86.35 | 1.93 | air |  |
| 9 | -54.28 | 3.14 | 1.84666 / 23.9 | element 5 |
| 10 | 20.02 | 0.79 | air |  |
| 11 | 37.61 | 4.32 | 1.68893 / 31.1 | element 6 |
| 12 | -27.42 | 1.64 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -30 | 4.81 | 1.68893 / 31.1 | element 7 |
| 15 | -16.25 | 3.26 | air |  |
| 16 | -70.84 | 1.74 | 1.66672 / 48.3 | element 8, asphere |
| 17 | -71.15 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.978E-05 | -5.434E-06 | -6.943E-06 | 8.968E-08 | -2.661E-08 | -5.298E-10 | 4.975E-11 | 2.249E-12 | -2.905E-13 | 0 | 0 | 0 |
| 16 | 0 | -3.497E-02 | 2.158E-05 | -5.938E-05 | 7.697E-07 | -1.356E-08 | -2.059E-08 | -5.547E-10 | 1.551E-10 | 4.771E-12 | -3.289E-13 | 1.87E-15 | -8.291E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.8 | mm | 0.147 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 74.6 | mm | 0.298 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 101.7 | mm | 0.407 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
