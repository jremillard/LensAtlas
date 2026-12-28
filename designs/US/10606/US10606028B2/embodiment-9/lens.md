# Wide-angle lens, 6 elements, 1.079 mm, f/1.6

- lens: US10606028B2/embodiment-9
- source: US10606028B2
- example: Embodiment 9, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.079
- f_number: 1.6
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.079 mm at f/1.6, with a half field
of 51 degrees.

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
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.38191 | 0.299523 | 1.535218 / 56.11525 | element 1, asphere |
| 2 | 0.589774 | 1.036786 | air | asphere |
| 3 | 4.36202 | 0.654844 | 1.650958 / 21.51361 | element 2, asphere |
| 4 | -71.2856 | 0.151471 | air | asphere |
| 5 | infinity | 0.009673 | air | stop |
| 6 | 1.433855 | 0.772687 | 1.535218 / 56.11525 | element 3, asphere |
| 7 | -1.5607 | 0.142559 | air | asphere |
| 8 | -1.91299 | 0.23948 | 1.650958 / 21.51361 | element 4, asphere |
| 9 | 2.517628 | 0.049512 | air | asphere |
| 10 | 1.854278 | 0.848614 | 1.690034 / 52.75338 | element 5, asphere |
| 11 | -1.85428 | 0.064973 | air | asphere |
| 12 | -71.4383 | 0.36943 | 1.650958 / 21.51361 | element 6, asphere |
| 13 | 11.98809 | 0.502863 | air | asphere |
| 14 | infinity | 0.21 | 1.523303 / 54.5172 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -5.67797 | -2.1236998E-02 | -2.4873E-04 | 4.49741E-04 |
| 2 | -0.87933 | 1.0055289E-01 | 8.6086021E-02 | -1.0556388E-01 |
| 3 | 6.916278 | 6.643672E-03 | 3.0193066E-02 | 2.3172548E-02 |
| 4 | 0 | -8.1970046E-02 | 1.8152266E-01 | 8.6660306E-02 |
| 6 | -2.59988 | -6.6820711E-02 | 2.5834805E-01 | -1.6427571E-01 |
| 7 | -0.56669 | 8.4611E-03 | -6.0853609E-02 | -2.7662359E-02 |
| 8 | -12.7703 | -7.2061685E-02 | -6.3544996E-02 | -2.5359468E-01 |
| 9 | -12.7071 | 1.6973449E-01 | -2.5477337E-01 | 9.3539036E-02 |
| 10 | -0.76722 | -1.6121617E-02 | -1.1564181E-02 | 1.4182496E-02 |
| 11 | -0.76722 | 1.6121617E-02 | 1.1564181E-02 | -1.4182496E-02 |
| 12 | -1203.7 | -3.1825343E-01 | 1.5927068E-01 | -8.9927038E-02 |
| 13 | -88.1459 | -1.8191938E-01 | 1.8385491E-01 | -2.4719712E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.079 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
