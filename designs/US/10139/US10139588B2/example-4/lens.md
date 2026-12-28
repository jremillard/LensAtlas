# Wide-angle lens, 10 elements, 5.219 mm, f/2.79

- lens: US10139588B2/example-4
- source: US10139588B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.219
- f_number: 2.79
- half_field_deg: 47.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 5.219 mm at f/2.79, with a half field
of 47.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.02839 | 3.507 | 1.85001 / 42.99 | element 1 |
| 2 | 9.78646 | 3.847 | air |  |
| 3 | -300.80908 | 2.328 | 1.61881 / 63.86 | element 2, asphere |
| 4 | 13.71578 | 2.692 | air | asphere |
| 5 | 61.61008 | 3.76 | 1.51999 / 51.28 | element 3 |
| 6 | -44.74492 | 0.873 | air |  |
| 7 | 20.47485 | 1 | 1.85001 / 42.99 | element 4 |
| 8 | 8.90136 | 6.921 | air |  |
| 9 | 32.47988 | 3.302 | 1.7275 / 28.62 | element 5 |
| 10 | -22.04767 | 7.649 | air |  |
| 11 | infinity | 1.498 | air | stop |
| 12 | -12109.84222 | 2.542 | 1.58157 / 61.87 | element 6 |
| 13 | -16.26277 | 0.2 | air |  |
| 14 | 374.10601 | 4.379 | 1.85001 / 25.39 | element 7 |
| 15 | 19.83154 | 0.2 | air |  |
| 16 | 16.33005 | 5.03 | 1.53342 / 63.73 | element 8 |
| 17 | -8.50304 | 2.887 | 1.85 / 22.5 | element 9 |
| 18 | -24.6194 | 0.2 | air |  |
| 19 | 25.71531 | 4.553 | 1.58313 / 59.44 | element 10, asphere |
| 20 | -24.40781 | 5 | air | asphere |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 5.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.7249405E-20 | 9.7609689E-04 | 1.6859674E-05 | -2.1900657E-05 | -4.815907E-07 | 4.118764E-07 | 1.4451245E-08 |
| 4 | 0 | -1.2109924E-19 | 8.7218007E-04 | 6.4875907E-05 | -2.1759689E-05 | -2.27556E-06 | 3.205456E-07 | 4.100335E-08 |
| 19 | 0 | 2.6020852E-19 | -9.0366952E-05 | -1.8275671E-05 | 6.8332594E-06 | 7.2054807E-07 | -8.4666672E-07 | 7.2989016E-08 |
| 20 | 0 | 4.98733E-19 | 1.0471714E-05 | -1.7309504E-05 | 4.3375959E-08 | 2.2923868E-06 | -4.6174299E-07 | -5.1157975E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -6.8752759E-09 | -2.9653851E-10 | 9.4176188E-11 | 3.8333992E-12 | -9.5825786E-13 | -3.1573376E-14 | 6.5373155E-15 |
| 4 | -4.1202298E-09 | -3.9921052E-10 | 5.6030544E-11 | -2.2351892E-12 | -1.2804451E-12 | 1.1024368E-13 | 2.2457018E-14 |
| 19 | 3.2321192E-08 | -4.6958756E-09 | -6.5329759E-10 | 1.1325232E-10 | 8.5118555E-12 | -1.3947932E-12 | -7.6828556E-14 |
| 20 | 1.9900536E-08 | 1.1904386E-10 | -4.0916173E-10 | 1.4598327E-11 | 4.1323605E-12 | -2.6516002E-13 | -1.2032563E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.5044117E-16 | -2.6676862E-17 | -3.1139831E-19 | 4.9716794E-20 |
| 4 | -1.1077057E-15 | -1.9650344E-16 | 3.597214E-18 | 6.7406876E-19 |
| 19 | 8.7160323E-15 | 4.3490773E-16 | -2.1918723E-17 | -1.1075058E-18 |
| 20 | 1.8936448E-15 | -9.9050806E-17 | -5.0113156E-18 | 6.047954E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.219 | mm | 0.0209 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.6 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.74698): a real chief ray at the printed half angle lands at
  5.75 mm (example 5 reaches 5.5 at 19.2 deg), in all five examples; 2ω and Ymax do not agree in the
  patent.
