# Zoom lens, 11 elements, 1 to 7.59 mm, f/2.05 to 2.88

- lens: US5299064A/example-1
- source: US5299064A
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.59
- f_number: 2.05 to 2.88
- half_field_deg: 26.2 to 3.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 3 aspheric surfaces. The focal length is 1 to 7.59 mm at f/2.05 to 2.88, with a half
field of 26.2 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 26.2 | 0.14 | 2.32 | 0.73 | 0.55 | 0.257546 |
| 2 | 3.05 | not given | not given | 1.48 | 0.97 | 0.24 | 1.04 | 0.2629232 |
| 3 | 7.59 | 2.88 | 3.7 | 2.28 | 0.18 | 0.7 | 0.58 | 0.2456782 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8187 | 0.1382 | 1.80518 / 25.4 | element 1 |
| 2 | 2.5436 | 0.553 | 1.51633 / 64.1 | element 2 |
| 3 | -49.6668 | 0.023 | air |  |
| 4 | 2.9388 | 0.4147 | 1.804 / 46.6 | element 3 |
| 5 | 29.1846 | d5 | air |  |
| 6 | -12.8333 | 0.0768 | 1.883 / 40.8 | element 4 |
| 7 | 0.9044 | 0.2611 | air |  |
| 8 | -1.3711 | 0.0768 | 1.51823 / 59 | element 5 |
| 9 | 1.1317 | 0.2688 | 1.80518 / 25.4 | element 6 |
| 10 | -19.0808 | d10 | air |  |
| 11 | infinity | 0.15 | air | stop |
| 12 | 1.2832 | 0.4762 | 1.51633 / 64.1 | element 7, asphere |
| 13 | -12.2173 | d13 | air |  |
| 14 | 1.962 | 0.0922 | 1.84666 / 23.8 | element 8 |
| 15 | 0.9932 | 0.023 | air |  |
| 16 | 1.0963 | 0.4608 | 1.62299 / 58.1 | element 9 |
| 17 | -4.1788 | d17 | air | asphere |
| 18 | 9.2166 | 0.0768 | 1.78472 / 25.7 | element 10 |
| 19 | 2.4326 | 0.4608 | air | asphere |
| 20 | infinity | 0.8602 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -6.8425E-02 | -2.0137E-02 | -1.1133E-02 |
| 17 | 0 | 2.6326E-02 | -3.4518E-02 | -5.9716E-02 |
| 19 | 0 | 4.1081E-02 | 5.2646E-02 | -1.1098E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 3.05 | mm | 0.02 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 7.59 | mm | 0.02 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints R9 = 1.317, with one decimal fewer than the other radii. It is read as 1.1317:
  with 1.317 the printed focal lengths are missed by up to 8 percent and the image does not stay in
  place, with 1.1317 they follow within 0.4 percent. Example 2, almost the same lens, has 1.1383.
- The text prints C = -3.4518 x 10^-1 for surface 17. It is read as -3.4518 x 10^-2: only then does
  the light come to a focus, at all three positions. Example 2 has -1.6544 x 10^-2.
- The table was read by an AI from the text of the patent and traced before it was taken.
