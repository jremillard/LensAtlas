# Miniature camera lens, 6 elements, 6.445 mm, f/2.6

- lens: US11435556B2/table-5
- source: US11435556B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.445
- f_number: 2.6
- half_field_deg: 22.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.445 mm at f/2.6, with a half field of
22.55 degrees.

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
- Half field: 22.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.557 | air | stop in the patent, stop |
| 2 | 1.52 | 0.584 | 1.497 / 81.61 | 1 in the patent, element 1, asphere |
| 3 | 8.425 | 0.073 | air | 2 in the patent, asphere |
| 4 | 4.693 | 0.595 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 7.256 | 0.125 | air | 4 in the patent, asphere |
| 6 | -22.066 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 6.196 | 0.353 | air | 6 in the patent, asphere |
| 8 | 608.436 | 0.23 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 3.026 | 0.551 | air | 8 in the patent, asphere |
| 10 | 18.717 | 0.324 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | -12.727 | 1.33 | air | 10 in the patent, asphere |
| 12 | -2.834 | 0.573 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | -9.399 | 0.392 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.126 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5589 | -1.971E-03 | 1.3E-02 | -1.3777E-02 | 1.413E-02 | 3.3771E-04 | -2.1023E-03 | -6.7396E-04 |
| 3 | -22.736 | 1.3278E-02 | 6.6551E-02 | 2.5837E-02 | 1.6685E-03 | -1.134E-02 | -1.8721E-02 | 8.9448E-03 |
| 4 | 7.0944 | 2.7108E-02 | 8.7334E-02 | 2.8573E-02 | -2.0355E-02 | -1.7339E-02 | 3.9062E-03 | 1.6154E-03 |
| 5 | 2.0753 | -3.7846E-02 | -5.2689E-03 | 2.6995E-02 | -5.7629E-03 | -2.9949E-02 | 1.8516E-02 | 9.7306E-05 |
| 6 | 78.52 | -5.0017E-02 | 1.3246E-01 | -5.4306E-02 | -1.728E-02 | 8.6862E-02 | -1.1775E-01 | 5.7268E-02 |
| 7 | -367.05 | 1.1815E-01 | -6.3036E-02 | 2.9416E-01 | 1.4533E-01 | -1.016E+00 | 1.5316E+00 | -7.5827E-01 |
| 8 | 9.9331 | -4.0528E-01 | 2.8528E-01 | 2.9508E-01 | -9.5884E-01 | 2.929E-02 | 1.904E+00 | -1.7904E+00 |
| 9 | -53.733 | -1.3805E-01 | 1.3709E-01 | -2.7432E-03 | -2.4657E-02 | -1.7144E-02 | -6.586E-02 | 5.6152E-02 |
| 10 | 89.275 | -6.8248E-02 | -4.9829E-03 | 2.9176E-02 | -2.7476E-03 | -3.3638E-03 | -3.5398E-04 | 3.4815E-04 |
| 11 | -31.771 | -4.7467E-02 | -1.635E-03 | 8.5328E-03 | 2.7887E-03 | -4.0351E-04 | -5.2067E-04 | 4.6959E-05 |
| 12 | -0.1362 | -6.3523E-02 | 2.9653E-02 | -4.9816E-03 | -3.7896E-04 | 3.8551E-04 | -4.7806E-05 | 3.5557E-07 |
| 13 | -6.5245 | -1.1238E-01 | 4.244E-02 | -1.0477E-02 | 9.8683E-04 | 2.2409E-04 | -8.4391E-05 | 8.2162E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.445 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.555 deg | 2.628 | mm | 0.0526 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
