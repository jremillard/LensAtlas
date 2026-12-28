# Wide-angle lens, 7 elements, 1.98 mm, f/2

- lens: US12276777B2/embodiment-4
- source: US12276777B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.98
- f_number: 2
- half_field_deg: 93.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Photographing module". It has 7 elements and 10 aspheric
surfaces. The focal length is 1.98 mm at f/2, with a half field of 93.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 93.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.192 | 0.525 | 1.804 / 46.5 | element 1 |
| 2 | 2.401 | 1.496 | air |  |
| 3 | 2.833 | 0.494 | 1.544 / 56 | element 2, asphere |
| 4 | 1.253 | 0.944 | air | asphere |
| 5 | 4.821 | 1.328 | 1.904 / 31.3 | element 3 |
| 6 | -9.3 | 0.548 | air |  |
| 7 | infinity | 0.183 | air | stop |
| 8 | 6.901 | 1.145 | 1.544 / 56 | element 4, asphere |
| 9 | -2.527 | 0.17 | air | asphere |
| 10 | -14.351 | 0.478 | 1.671 / 19.2 | element 5, asphere |
| 11 | 2.151 | 0.172 | air | asphere |
| 12 | 3.618 | 1.459 | 1.544 / 56 | element 6, asphere |
| 13 | -10.404 | 1.084 | air | asphere |
| 14 | 2.028 | 1.125 | 1.544 / 56 | element 7, asphere |
| 15 | 3.781 | 0.6 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.596 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -7.7957 | -2.9281E-02 | 4.9113E-03 | 2.4239E-04 | -2.7579E-04 | 3.6149E-05 | 1.8434E-06 | -4.7988E-07 |
| 4 | -1.7429 | -2.1142E-02 | 1.6745E-02 | -5.44E-03 | 1.808E-03 | -3.0708E-04 | -1.1169E-05 | 1.4977E-05 |
| 8 | -12.798 | 2.0752E-02 | -9.183E-03 | 1.4493E-02 | -4.4387E-03 | -1.4906E-02 | 1.4777E-02 | -4.5638E-03 |
| 9 | -2.4123 | -2.7662E-02 | -6.4631E-03 | 3.4828E-02 | -3.066E-02 | 4.2499E-03 | 2.8664E-03 | -9.098E-04 |
| 10 | 98.625 | -1.4141E-01 | 4.62E-02 | 1.0945E-02 | -2.3103E-02 | 9.3239E-03 | -4.8444E-03 | 1.5323E-03 |
| 11 | -4.9242 | -6.6752E-02 | 3.1579E-02 | -6.2158E-03 | -5.6672E-04 | 2.744E-04 | 2.5251E-05 | -9.9767E-06 |
| 12 | -2.2507 | -6.4702E-03 | -1.1661E-02 | 7.0677E-03 | -1.7022E-03 | 4.9833E-05 | 4.5818E-05 | -5.6187E-06 |
| 13 | 4.096 | -4.9892E-02 | 2.0451E-02 | -6.9261E-03 | 1.2226E-03 | -2.209E-05 | -2.7136E-05 | 3.2054E-06 |
| 14 | -3.4593 | -1.6743E-03 | -5.4844E-04 | 1.1426E-04 | -2.889E-05 | 7.7543E-07 | 4.182E-07 | -2.9675E-08 |
| 15 | -0.36572 | -1.9103E-02 | 1.8E-03 | -1.5891E-04 | -5.407E-06 | 1.6648E-06 | -2.2953E-08 | -4.8381E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.89 | mm | 0.0311 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.54 | mm | 0.0283 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6.53 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element5` (calculated -2.75576): about 0.9% low for the printed index
  1.671/19.2; consistent with focal lengths computed at a longer-than-listed reference (near 546-555
  nm).
