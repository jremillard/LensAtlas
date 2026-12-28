# Wide-angle lens, 6 elements, 2.93 mm, f/2.08

- lens: US9103962B2/embodiment-7
- source: US9103962B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.08
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Wide-angle optical lens assembly".
It has 6 elements and 10 aspheric surfaces. The focal length is 2.93 mm at f/2.08, with a half field
of 46 degrees.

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
- Half field: 46.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.387 | 0.889 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.767 | 2.519 | air | asphere |
| 3 | -1.955 | 0.5 | 1.583 / 30.2 | element 2, asphere |
| 4 | -1.824 | 0.52 | air | asphere |
| 5 | 101.847 | 1.516 | 1.53 / 55.8 | element 3, asphere |
| 6 | -3.234 | -0.142 | air | asphere |
| 7 | infinity | 0.946 | air | stop |
| 8 | 13.326 | 1.418 | 1.589 / 61.3 | element 4 |
| 9 | -3.037 | 0.453 | air |  |
| 10 | -1.553 | 0.583 | 1.632 / 23.4 | element 5, asphere |
| 11 | -35.396 | 0.114 | air | asphere |
| 12 | 2.865 | 1 | 1.53 / 55.8 | element 6, asphere |
| 13 | -15.328 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10 | 2.3683E-02 | -4.4242E-03 | 6.0152E-04 | -6.1003E-05 | 4.18E-06 | -1.627E-07 | 2.6776E-09 |
| 2 | -0.90974 | 3.6901E-02 | 4.7567E-03 | -5.2174E-03 | 2.0848E-03 | -5.175E-04 | 6.7258E-05 | -3.4367E-06 |
| 3 | -3.6626 | 3.7032E-05 | 1.6311E-02 | -1.5064E-02 | 5.9231E-03 | -1.1603E-03 | 1.1169E-04 | -4.2269E-06 |
| 4 | -5.6849 | -4.6717E-03 | 3.2698E-02 | -2.3956E-02 | 9.4515E-03 | -2.1002E-03 | 2.7754E-04 | -1.786E-05 |
| 5 | 20 | 6.9767E-02 | -4.8642E-02 | 2.6098E-02 | -1.0857E-02 | 3.0796E-03 | -5.0589E-04 | 3.6995E-05 |
| 6 | -49.43 | -1.266E-01 | 1.4085E-01 | -1.1649E-01 | 6.1592E-02 | -1.9353E-02 | 3.2269E-03 | -2.1029E-04 |
| 10 | -5.5581 | -5.0647E-03 | -3.6474E-02 | 4.9002E-02 | -3.9721E-02 | 1.8123E-02 | -4.296E-03 | 4.1339E-04 |
| 11 | 5.3152 | 6.2647E-02 | -4.3566E-02 | 2.8443E-02 | -1.404E-02 | 4.4322E-03 | -7.6265E-04 | 5.4025E-05 |
| 12 | -15.061 | -1.3352E-02 | 6.79E-03 | -3.0264E-03 | 6.6473E-04 | -3.0602E-06 | -1.4898E-05 | 1.2408E-06 |
| 13 | 2.5652 | -2.3366E-02 | 1.2726E-02 | -6.7181E-03 | 2.3621E-03 | -5.2293E-04 | 6.8187E-05 | -3.8475E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.37 | mm | 0.155 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.34 | mm | 0.0347 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.64 | mm | 0.0371 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
