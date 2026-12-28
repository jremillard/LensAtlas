# Miniature camera lens, 6 elements, 4.037 mm, f/2

- lens: US10935765B2/embodiment-1
- source: US10935765B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.037
- f_number: 2
- half_field_deg: 41.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.037 mm at f/2, with a half field of
41.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.025 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.204 | air | stop in the patent, stop |
| 2 | 2.123 | 0.347 | 1.7112 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.944 | 0.078 | air | 2 in the patent, asphere |
| 4 | 4.782 | 0.627 | 1.5446 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 16.201 | 0.035 | air | 4 in the patent, asphere |
| 6 | 5.241 | 0.23 | 1.6286 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.69 | 0.189 | air | 6 in the patent, asphere |
| 8 | 11.944 | 0.535 | 1.6545 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -6.752 | 0.458 | air | 8 in the patent, asphere |
| 10 | -3.271 | 0.388 | 1.7275 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -15.256 | 0.135 | air | 10 in the patent, asphere |
| 12 | 1.537 | 1.017 | 1.5121 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.545 | 0.442 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.436 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11021 | -1.3887598E-02 | -2.682206E-03 | -1.5469144E-02 | 1.4637598E-02 | -8.370981E-03 | 5.474282E-03 | -1.54975E-03 |
| 3 | 8.6138 | -1.1240073E-02 | -4.6920316E-02 | 3.4368839E-02 | 4.653032E-03 | -1.2456763E-02 | 4.565027E-03 | -1.339736E-03 |
| 4 | 6.6257 | 3.0763073E-02 | -2.8780573E-02 | 1.1869796E-02 | 4.1552458E-02 | -2.8028993E-02 | -1.779252E-03 | 1.384889E-03 |
| 5 | -423.89 | -2.7632165E-02 | 1.6824477E-02 | -1.3625319E-01 | 6.9898957E-02 | 1.542758E-02 | -1.3103549E-02 | 7.92687E-04 |
| 6 | 2.8175 | -1.2525993E-01 | -9.53076E-04 | -3.7874847E-02 | -3.3442834E-02 | 8.685511E-02 | -3.1422189E-02 | 1.81263E-03 |
| 7 | -14.376 | -9.641973E-03 | 4.3797352E-02 | -1.2989908E-01 | 1.9645598E-01 | -1.2935823E-01 | 3.2657325E-02 | 7.27441E-04 |
| 8 | -21.797 | 1.728401E-03 | -1.9682043E-02 | 7.1438661E-02 | -5.4175965E-02 | -3.362129E-03 | 2.3893751E-02 | -8.986578E-03 |
| 9 | -179.62 | -1.404477E-03 | -7.6728211E-02 | 1.2440929E-01 | -9.7224797E-02 | 4.2818235E-02 | -6.516794E-03 | -4.18237E-04 |
| 10 | -27.065 | 1.4499593E-01 | -2.9206891E-01 | 3.9248167E-01 | -4.3926655E-01 | 3.0488212E-01 | -1.1608668E-01 | 1.7727563E-02 |
| 11 | -27.489 | -9.3019618E-02 | 2.0935475E-01 | -2.6305346E-01 | 1.7427567E-01 | -6.5242223E-02 | 1.27E-02 | -9.88E-04 |
| 12 | -10.614 | -9.3019618E-02 | 3.1240475E-02 | -3.323365E-03 | 8.33448E-07 | 4E-05 | 2.28E-06 | -8.01E-07 |
| 13 | -4.5291 | -1.3396979E-01 | 1.5476014E-02 | -2.700396E-03 | 1.84651E-04 | 3.29E-06 | -5.87E-07 | -1.5E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.037 | mm | 0.0161 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
