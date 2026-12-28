# Wide-angle lens, 6 elements, 2.4 mm, f/2.3

- lens: US10459195B2/example-2
- source: US10459195B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.3
- half_field_deg: 56.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens
and imaging apparatus". It has 6 elements and 4 aspheric surfaces. The focal length is 2.4 mm at
f/2.3, with a half field of 56.2 degrees.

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
- Half field: 56.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.6147 | 1.5019 | 1.8042 / 46.5 | element 1 |
| 2 | 4.2222 | 1.2428 | air |  |
| 3 | -56.8489 | 1.5 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.6494 | 1.8161 | air | asphere |
| 5 | 11.4009 | 7.7693 | 1.8515 / 40.78 | element 3 |
| 6 | -7.419 | 1.1002 | air |  |
| 7 | infinity | 0.9835 | air | stop |
| 8 | 6.0933 | 2.4064 | 1.55032 / 75.5 | element 4 |
| 9 | -3.7498 | 0.2644 | air |  |
| 10 | -3.4734 | 1.5 | 1.80809 / 22.76 | element 5 |
| 11 | 27.7368 | 0.1 | air |  |
| 12 | 11.5212 | 1.6706 | 1.53112 / 55.3 | element 6, asphere |
| 13 | -4.0534 | 3.2415 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21121.444 | 1.7348943E-18 | 7.0605441E-03 | 7.3305304E-03 | -1.2363881E-03 | -1.998682E-03 | 3.777059E-04 | 2.8464733E-04 |
| 4 | 0.0120456 | 1.4385317E-17 | 2.8056728E-02 | -2.6973577E-02 | 2.1484138E-02 | 3.3014022E-03 | -1.0522105E-02 | 9.7325067E-04 |
| 12 | -0.36796498 | -3.2630485E-18 | -3.3236688E-03 | -3.2404276E-03 | 1.7403955E-03 | 2.5517546E-04 | -3.4470504E-04 | -5.2273752E-06 |
| 13 | -0.0395467 | 2.2097799E-18 | 1.1017258E-03 | 3.3336154E-03 | -2.760713E-03 | 1.2107436E-04 | 7.0538811E-04 | -2.1681223E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -5.8711912E-05 | -2.6024467E-05 | 5.5615815E-06 | 1.5327604E-06 | -3.2840131E-07 | -5.5975201E-08 | 1.1560817E-08 |
| 4 | 2.4585663E-03 | -4.1062745E-04 | -3.3739098E-04 | 6.188279E-05 | 2.8617182E-05 | -4.7663167E-06 | -1.4998986E-06 |
| 12 | 3.5923635E-05 | -8.1450375E-07 | -2.1934055E-06 | 6.9097052E-08 | 8.124481E-08 | -2.3465217E-09 | -1.7982234E-09 |
| 13 | -6.5151006E-05 | 4.4752017E-05 | -1.8409543E-06 | -4.4382098E-06 | 8.3041793E-07 | 2.3858658E-07 | -6.527614E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.1526559E-09 | -2.1930296E-10 | -1.0210619E-11 | 1.7041722E-12 |
| 4 | 1.8763678E-07 | 4.5222582E-08 | -2.9971815E-09 | -6.0617805E-10 |
| 12 | 3.8099155E-11 | 2.1886911E-11 | -2.4372287E-13 | -1.1275942E-13 |
| 13 | -6.6783559E-09 | 2.2131891E-09 | 7.6279594E-11 | -2.8404157E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
