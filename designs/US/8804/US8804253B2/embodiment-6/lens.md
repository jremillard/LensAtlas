# Miniature camera lens, 5 elements, 4.23 mm, f/2.5

- lens: US8804253B2/embodiment-6
- source: US8804253B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.5
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 4.23 mm at f/2.5, with a half field of 33.5
degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.192 | air | stop |
| 2 | 1.57328 | 0.522 | 1.569 / 71.3 | element 1, asphere |
| 3 | 8.5776 | 0.103 | air | asphere |
| 4 | -11.7911 | 0.275 | 1.634 / 23.8 | element 2, asphere |
| 5 | 7.3908 | 0.13 | air | asphere |
| 6 | 2.06725 | 0.275 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.07191 | 0.707 | air | asphere |
| 8 | 18.747 | 0.559 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.4437 | 0.387 | air | asphere |
| 10 | -30.9182 | 0.685 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.24612 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.524072 | -6.00458E-03 | -1.73646E-02 | -4.22009E-02 | 2.11808E-02 | -3.86145E-02 | 0 |
| 3 | -1 | -3.19196E-02 | -1.01897E-01 | -2.79502E-02 | 1.25143E-01 | -8.38965E-02 | 0 |
| 4 | 8.62106 | 1.79681E-01 | -1.90074E-01 | 1.93282E-01 | -5.50384E-02 | -2.5003E-03 | 0 |
| 5 | -1 | 1.29569E-01 | 4.24791E-02 | 2.26998E-02 | 2.42155E-02 | -1.50838E-02 | 0 |
| 6 | -1.6489 | -2.57074E-01 | 1.92882E-01 | -1.71504E-01 | 1.91775E-01 | -3.99901E-02 | 0 |
| 7 | -5.15045 | -1.29521E-01 | 3.33587E-02 | 3.92944E-02 | -2.98986E-02 | 3.66977E-02 | 4.24777E-04 |
| 8 | -1 | 3.74251E-03 | 2.22491E-02 | -1.00815E-01 | 1.101E-01 | -5.83441E-02 | 1.15391E-02 |
| 9 | -3.96485 | 5.10663E-03 | -1.10455E-02 | 4.50787E-03 | 6.27601E-03 | -3.35486E-03 | 3.16525E-04 |
| 10 | -1 | -1.70262E-01 | 1.17488E-02 | 1.9973E-02 | -3.69322E-03 | 6.30742E-04 | -2.48583E-04 |
| 11 | -0.955826 | -1.62983E-01 | 6.12811E-02 | -2.10808E-02 | 4.96922E-03 | -6.85044E-04 | 3.98711E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.13 | mm | 0.057 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 77.5 | mm | 0.62 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.39 | mm | 0.0431 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
