# Phone camera lens, 4 plastic elements, 2.96 mm, f/2.39

- lens: US8730589B2/embodiment-5
- source: US8730589B2
- example: Embodiment 5, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.39
- half_field_deg: 37.63
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Hon Hai (Foxconn) for a phone camera with a zoom made in software. All eight surfaces are
aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 1.89 | 0.63 | 1.54 / 56.1 | element 1, asphere |
| 3 | -2.84 | 0.03 | air | asphere |
| 4 | 10.06 | 0.28 | 1.64 / 23.9 | element 2, asphere |
| 5 | 1.74 | 0.5 | air | asphere |
| 6 | -3.8 | 0.71 | 1.53 / 56.0 | element 3, asphere |
| 7 | -0.8 | 0.25 | air | asphere |
| 8 | 9.53 | 0.35 | 1.53 / 56.0 | element 4, asphere |
| 9 | 0.82 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 58.6 | filter |
| 11 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.7 | -2.13E-02 | 2.67E-02 | -3.549E-01 | 4.778E-01 | -3.586E-01 |
| 3 | 0 | -2.5E-03 | -5.67E-02 | 1.687E-01 | -3.725E-01 | 5.2E-02 |
| 4 | 0 | -4.72E-02 | -8.8E-02 | 5.56E-01 | -5.416E-01 | 5.35E-02 |
| 5 | -12.63 | 2.265E-01 | -4.545E-01 | 7.372E-01 | -4.416E-01 | 3.65E-02 |
| 6 | 9.55 | 1.35E-01 | -1.109E-01 | 5.26E-02 | 6.28E-02 | -3.33E-02 |
| 7 | -4.97 | -2.805E-01 | 6.024E-01 | -7.767E-01 | 5.443E-01 | -1.372E-01 |
| 8 | 0 | -1.086E-01 | -2.4E-02 | 3.16E-02 | -5.7E-03 | 5E-05 |
| 9 | -5.67 | -1.042E-01 | 3.19E-02 | -8.1E-03 | 9.5E-04 | -4.6E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.057 | printed | table 20 |
| bf | paraxial image distance from the last surface |  | 0.57 | mm | 0.062 | printed | table 17 |
| f_L1 | focal length of surfaces 2 to 3 alone |  | 2.182 | mm | 0.044 | printed | the text behind table 20 |
| f_L2 | focal length of surfaces 4 to 5 alone |  | -3.326 | mm | 0.067 | printed | the text behind table 20 |
| f_L3 | focal length of surfaces 6 to 7 alone |  | 1.75 | mm | 0.035 | printed | the text behind table 20 |
| f_L4 | focal length of surfaces 8 to 9 alone |  | -1.694 | mm | 0.034 | printed | the text behind table 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only (1.54, 1.53, 1.64). With 1.5445, 1.5345 and
  1.642, which are usual for such plastics, all printed focal lengths follow within 0.5 %, the whole
  lens within 2.3 %.
- The focal length of the table is 3.003 mm, the patent prints 2.96 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
