# Wide-angle lens, 6 elements, 1.6 mm, f/2.2

- lens: US12411308B2/embodiment-2
- source: US12411308B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- f_number: 2.2
- half_field_deg: 75.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and photographing module". It has 6
elements and 12 aspheric surfaces. The focal length is 1.6 mm at f/2.2, with a half field of 75.5
degrees.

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
- Half field: 75.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.773 | 1.537 | 1.544 / 56 | element 1, asphere |
| 2 | 2.041 | 1.891 | air | asphere |
| 3 | -37.686 | 3.032 | 1.661 / 20.4 | element 2, asphere |
| 4 | -9.372 | 0.809 | air | asphere |
| 5 | infinity | 0.074 | air | stop |
| 6 | -13.62 | 0.815 | 1.806 / 40.7 | element 3, asphere |
| 7 | -6.293 | 0.04 | air | asphere |
| 8 | 2.168 | 1.52 | 1.544 / 56 | element 4, asphere |
| 9 | -2.129 | 0.103 | air | asphere |
| 10 | -1.838 | 1.172 | 1.661 / 20.4 | element 5, asphere |
| 11 | 12.301 | 0.042 | air | asphere |
| 12 | 2.05 | 0.888 | 1.544 / 56 | element 6, asphere |
| 13 | 3.512 | 0.526 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.877 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.3631 | 3.4251E-03 | -1.543E-04 | 5.2803E-06 | -1.0809E-07 | 1.2384E-09 | -5.0892E-12 | 0 |
| 2 | -0.85693 | 4.6821E-03 | 1.5062E-03 | 2.3959E-04 | -3.4239E-05 | 7.2912E-06 | -1.2228E-06 | 0 |
| 3 | 26.441 | -1.4467E-02 | 1.7731E-03 | -7.7514E-04 | 4.3488E-05 | 2.9361E-05 | -3.6805E-06 | 0 |
| 4 | 15.74 | 7.9229E-03 | -2.9248E-03 | 6.7067E-05 | 4.3231E-04 | -2.018E-04 | 2.3532E-05 | 0 |
| 6 | 0 | 3.2489E-02 | -2.0378E-02 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 1.4854E-03 | -1.0157E-02 | 0 | 0 | 0 | 0 | 0 |
| 8 | -2.6116 | -1.427E-02 | -9.7908E-04 | -1.3066E-03 | -1.8433E-03 | 1.1264E-03 | -9.147E-05 | 0 |
| 9 | 0.06763 | -1.6687E-02 | 1.4355E-02 | -2.0293E-03 | 1.0247E-03 | -2.1187E-04 | 4.794E-05 | 0 |
| 10 | -4.2512 | -1.2574E-02 | -8.4726E-03 | 9.5779E-03 | -1.4932E-04 | -7.4822E-04 | 1.492E-04 | -2.6438E-05 |
| 11 | 28.26 | 3.5761E-02 | 6.7284E-05 | -3.9852E-04 | -2.9977E-04 | 1.2385E-04 | -4.706E-05 | 5.4942E-06 |
| 12 | -4.9619 | -2.1072E-02 | 7.5046E-03 | -6.6367E-04 | 2.0516E-04 | -3.6165E-05 | -2.2317E-06 | 5.5794E-07 |
| 13 | -5.7951 | -3.0853E-02 | 3.4841E-03 | 1.1506E-03 | -4.1726E-04 | 1.1857E-05 | 2.2161E-05 | -2.8203E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.95 | mm | 0.144 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.76 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.43 | mm | 0.0594 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 18.1003): table prints 17.95, but nd 1.661 gives
  18.10; the patent's element focal lengths for this material correspond to about n=1.667 (e line or
  other index).
- **Doubtful value** `f_element5` (calculated -2.34191): same, -2.32 printed vs -2.342 from nd
  1.661.
