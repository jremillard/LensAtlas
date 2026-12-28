# Wide-angle lens, 8 elements, 2.02 mm, f/2.23

- lens: US12681273B2/embodiment-8
- source: US12681273B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.02
- f_number: 2.23
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 8 aspheric surfaces. The focal length
is 2.02 mm at f/2.23, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.7128 | 0.8 | 1.693 / 53.2 | element 1, asphere |
| 2 | 1.6915 | 1.28 | air | asphere |
| 3 | -11.2097 | 0.8 | 1.614 / 25.7 | element 2, asphere |
| 4 | -57.7174 | 0.458 | air | asphere |
| 5 | infinity | 0.065 | air | stop |
| 6 | -9.3648 | 1.178 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.3615 | 0 | air | asphere |
| 8 | infinity | 0.1 | air |  |
| 9 | -69.4748 | 1.4 | 1.804 / 46.6 | element 4 |
| 10 | -3.4866 | 0.869 | air |  |
| 11 | 11.9927 | 2.007 | 1.772 / 49.6 | element 5 |
| 12 | -3.2627 | 0.005 | 1.55 / 43.9 | element 6 |
| 13 | -3.2627 | 0.8 | 1.946 / 17.9 | element 7 |
| 14 | 14.0712 | 0.299 | air |  |
| 15 | 5.7234 | 1.475 | 1.544 / 55.9 | element 8, asphere |
| 16 | -11.4132 | 0.1 | air | asphere |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 1.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.8552 | 5.277425E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -2.03177 | 3.37079E-02 | -8.206949E-04 | -4.049706E-05 | 3.080869E-05 | 1.351533E-05 | 0 | 0 |
| 3 | 31.1662 | -1.793638E-02 | 6.81549E-03 | -1.551786E-04 | -6.885607E-05 | 3.365818E-16 | -1.38143E-18 | -1.590097E-20 |
| 4 | 90 | 1.012287E-02 | 3.095616E-02 | -1.933312E-02 | 1.387696E-02 | -1.488117E-16 | -1.545271E-18 | -1.60485E-20 |
| 6 | 77.5593 | 1.147674E-02 | 2.815044E-02 | -2.086328E-02 | 2.164476E-02 | -1.48714E-16 | -1.545274E-18 | -1.604852E-20 |
| 7 | -0.81399 | -2.816177E-03 | 1.186841E-03 | 5.300616E-04 | 5.002257E-05 | -1.522227E-16 | -1.545521E-18 | -1.604384E-20 |
| 15 | 2.54127 | -4.783102E-03 | -4.604575E-04 | -2.033507E-06 | -6.457199E-06 | -2.770639E-15 | -2.671508E-18 | -1.64856E-20 |
| 16 | -36.5298 | 9.46152E-03 | -8.651442E-04 | -4.310939E-05 | 2.790976E-06 | 6.239353E-14 | 1.061363E-17 | -1.008045E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02 | mm | 0.00808 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.83 | mm | 0.0226 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.8 | mm | 0.182 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.02 | mm | 0.0722 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.52 | mm | 0.0282 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00021 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 7.23 | mm | 0.0578 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
