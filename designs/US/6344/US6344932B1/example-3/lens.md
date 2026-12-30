# Zoom lens, 11 elements, 1 to 9.67 mm, f/1.66 to 2.67

- lens: US6344932B1/example-3
- source: US6344932B1
- example: Example 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.67
- f_number: 1.66 to 2.67
- half_field_deg: 26.55 to 2.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 1 to 9.67 mm at f/1.66 to
2.67, with a half field of 26.55 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 26.55 | 0.14 | 2.52 | 1.18 | 0.61 | 0.6470684 |
| 2 | 5.61 | not given | not given | 1.91 | 0.74 | 0.5 | 1.29 | 0.651534 |
| 3 | 9.67 | 2.67 | 2.95 | 2.25 | 0.41 | 1.34 | 0.45 | 0.657331 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.523 | 0.19 | 1.84666 / 23.8 | element 1 |
| 2 | 3.344 | 1.03 | 1.696797 / 55.5 | element 2 |
| 3 | -114.984 | 0.05 | air |  |
| 4 | 3.076 | 0.66 | 1.696797 / 55.5 | element 3 |
| 5 | 8.402 | d5 | air |  |
| 6 | 7.328 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1 | 0.46 | air |  |
| 8 | -1.173 | 0.22 | 1.58913 / 61.1 | element 5, asphere |
| 9 | 1.622 | 0.06 | air |  |
| 10 | 1.92 | 0.39 | 1.84666 / 23.8 | element 6 |
| 11 | 57.279 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 1.363 | 0.89 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -4.724 | 0.04 | air | asphere |
| 15 | 2.1 | 0.15 | 1.84666 / 23.8 | element 8 |
| 16 | 1.242 | d16 | air |  |
| 17 | 2.591 | 0.64 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -1.944 | 0.14 | 1.84666 / 23.8 | element 10 |
| 19 | -3.658 | d19 | air |  |
| 20 | infinity | 0.82 | 1.51633 / 64.2 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -4.50456 | -3.09884E-01 | 2.50989E-01 | 6.4844E-01 | -2.27707E+00 | 6.82481E-02 |
| 13 | -1.91329 | 3.85319E-02 | 4.7181E-03 | -2.5526E-03 | 7.78379E-04 | 0 |
| 14 | -6.13608 | 9.23044E-03 | 2.23193E-02 | -1.69313E-02 | 4.73874E-03 | 0 |
| 17 | -10.6759 | 6.50657E-02 | -4.8477E-02 | -2.3297E-02 | 1.11685E-01 | -9.25738E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.12 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 5.61 | mm | 0.12 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 9.67 | mm | 0.12 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the letter E twice for surface 8: -2.27707 and 6.82481E-02. The second one is F,
  the 12th power, as in the other lists.
- The text prints k = -1.06759 for surface 17. The power of ten is lost: with k = -10.6759 the light
  comes to a focus at all three positions, and the other examples have -11 to -15 at this surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
