# Miniature camera lens, 5 elements, 3.826 mm, f/2.81

- lens: US8654242B2/example-10
- source: US8654242B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.826
- f_number: 2.81
- half_field_deg: 37.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.826 mm at f/2.81, with a half field of 37.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.552 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.794 | 0.597 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -15.241 | 0.033 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 2.06 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.292 | 0.604 | air | asphere |
| 6 | 5.256 | 1.076 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.528 | 0.218 | air | asphere |
| 8 | -1.234 | 0.453 | 1.632 / 23.41 | element 4, asphere |
| 9 | -1.133 | 0.411 | air | asphere |
| 10 | 7.226 | 0.648 | 1.632 / 23.41 | element 5, asphere |
| 11 | 1.418 | 0.499 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.69209 | 5.2106E-03 | 1.4389E-02 | -4.7556E-02 | 1.0714E-01 | -9.2454E-02 | 3.2977E-02 |
| 2 | 12.11 | -2.9709E-02 | 2.3913E-01 | -4.2925E-01 | 6.4063E-01 | -6.4759E-01 | 3.4145E-01 |
| 4 | -9.7334 | -7.9196E-02 | 1.8988E-01 | -7.6588E-02 | -3.7412E-01 | 7.5641E-01 | -4.3044E-01 |
| 5 | -3.7509 | -4.3905E-02 | 7.8331E-02 | 1.5738E-03 | -1.5496E-01 | 2.2392E-01 | -1.0266E-01 |
| 6 | 12.084 | -1.8387E-02 | -2.1808E-02 | 2.7119E-02 | -2.6987E-02 | 9.516E-03 | -1.112E-03 |
| 7 | -0.50031 | -1.3089E-02 | 1.6455E-02 | -1.9307E-02 | 1.0697E-02 | -3.9845E-03 | 6.6084E-04 |
| 8 | -0.57182 | 4.8335E-02 | 4.7253E-02 | -3.2998E-03 | -3.132E-03 | 1.1277E-03 | -1.2406E-04 |
| 9 | -2.5945 | -7.6929E-02 | 5.4855E-02 | -5.1051E-03 | 1.6342E-03 | -1.0678E-03 | 1.305E-04 |
| 10 | -30 | -1.3156E-01 | 3.2407E-02 | -2.2211E-03 | -9.0932E-04 | 1.6975E-04 | -6.3405E-07 |
| 11 | -5.7247 | -7.0789E-02 | 2.2784E-02 | -5.7758E-03 | 9.2623E-04 | -8.7481E-05 | 3.6677E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.826 | mm | 0.0153 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.95 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.552 deg | 2.98 | mm | 0.0596 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
