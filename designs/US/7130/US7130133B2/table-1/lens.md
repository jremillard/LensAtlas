# Digital camera lens with three molded glass lenses, f = 4.81 mm, f/2.8

- lens: US7130133B2/table-1
- source: US7130133B2
- example: Tables 1 and 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.809
- f_number: 2.8
- half_field_deg: 27.88
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens by Hon Hai for a digital camera. The stop is in front, and three molded glass lenses
with six aspheric faces follow. The third lens has wavy faces that send the light steeply enough
onto the sensor.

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
- Half field: 27.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3368858 | air | stop |
| 2 | 2.233335 | 1.341358 | 1.58313 / 59.4 (L-BAL42) | asphere |
| 3 | -4.047142 | 0.3481508 | air | asphere |
| 4 | -1.448204 | 0.648517 | 1.68893 / 31.1 (L-TIM28) | asphere |
| 5 | -5.082457 | 0.7580749 | air | asphere |
| 6 | 3.312555 | 1.535315 | 1.6935 / 53.2 (L-LAL13) | asphere |
| 7 | 3.976625 | 0.5495617 | air | asphere |
| 8 | infinity | 0.3164125 | 1.523 / 58.6 (B270) | cover glass |
| 9 | infinity | 0.5787164 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.736287E-03 | -1.7037427E-02 | 1.286038E-02 | -1.1864836E-02 |
| 3 | 0 | -9.7374295E-02 | 3.0868786E-02 | -1.4535324E-02 | 2.1773111E-03 |
| 4 | 0 | -1.0229721E-01 | 2.6279385E-01 | -1.4958795E-01 | 4.103175E-02 |
| 5 | 0 | -8.9026993E-02 | 1.5340881E-01 | -6.4886346E-02 | 1.3833151E-02 |
| 6 | 0 | -1.0201444E-01 | 2.3702697E-02 | -4.4555483E-03 | -3.0694477E-04 |
| 7 | 0 | -5.8282397E-02 | 8.0708413E-03 | -1.1444392E-03 | 4.6453872E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.809 | mm | 0.0192 | printed | below Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints only the glass names. The indexes are the ones of the Ohara catalog, for B270 of
  the Schott catalog.
- The full field of view is printed as 55.76 degrees.
- The text names six aspheric coefficients. Table 2 has five columns: a_1 (r², all zero) to a_5
  (r¹⁰).
- The table was read by an AI from the text of the patent and traced before it was taken.
