# Miniature camera lens, 7 elements, 3.884 mm, f/2.16

- lens: US10247922B1/embodiment-3
- source: US10247922B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.884
- f_number: 2.16
- half_field_deg: 37.37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Camera optical lens". It has 7 elements and 14 aspheric
surfaces. The focal length is 3.884 mm at f/2.16, with a half field of 37.37 degrees.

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
- Half field: 37.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.849 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.388 | 0.04 | air | 2 in the patent, asphere |
| 4 | 1.964 | 0.489 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 22.239 | 0.04 | air | 4 in the patent, asphere |
| 6 | 28.547 | 0.328 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | -5.167 | 0.15 | air | 6 in the patent, asphere |
| 8 | 1.831 | 0.384 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.05 | 1.2 | air | 8 in the patent, asphere |
| 10 | -3.083 | 0.392 | 1.755 / 51.16 | 9 in the patent, element 5, asphere |
| 11 | -1.773 | 0.03 | air | 10 in the patent, asphere |
| 12 | 15.368 | 0.814 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 8.831 | 0.09 | air | 12 in the patent, asphere |
| 14 | 2.059 | 0.32 | 2.0018 / 19.32 | 13 in the patent, element 7, asphere |
| 15 | 1.284 | 0.428 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -20.052 | -8.9152E-02 | -5.2603E-03 | 2.4056E-02 | -2.5855E-02 | 7.6109E-03 | 9.2465E-03 | -6.0169E-03 |
| 3 | -5.634 | -7.2926E-02 | -2.2719E-02 | 3.4539E-02 | -2.8536E-03 | -6.5778E-03 | 4.7053E-04 | -2.423E-03 |
| 4 | 0.4367 | -1.4729E-01 | 7.2147E-02 | -6.6595E-05 | -9.2427E-03 | 8.2528E-04 | 9.3517E-04 | 1.7233E-03 |
| 5 | 0 | -1.0749E-01 | 4.7341E-02 | 2.5956E-03 | -7.3273E-03 | -1.0913E-02 | -1.094E-03 | 1.3956E-02 |
| 6 | 0 | 7.8799E-03 | -5.9311E-03 | -4.3109E-03 | -1.3232E-02 | 0 | 0 | 0 |
| 7 | 0 | 8.253E-03 | 4.88E-02 | -2.4304E-02 | -1.3276E-02 | 4.4322E-03 | 5.4405E-03 | -6.4325E-03 |
| 8 | 0.46985 | -1.1166E-01 | 3.5858E-02 | -1.9837E-02 | 9.4406E-04 | -9.8542E-04 | 2.5414E-03 | -2.6468E-03 |
| 9 | 0.46762 | -7.1386E-02 | -1.1162E-02 | 2.0489E-03 | 3.1487E-03 | -3.1722E-03 | -2.6697E-03 | 8.6675E-04 |
| 10 | 3.2444 | 3.5847E-02 | 1.194E-02 | -4.1535E-03 | -1.233E-03 | 7.9311E-05 | 1.2563E-04 | 3.7435E-07 |
| 11 | -3.3857 | -1.7681E-02 | 2.854E-02 | -6.2311E-03 | -7.5228E-04 | 5.5229E-05 | 2.0012E-05 | 3.6797E-05 |
| 12 | -70.434 | -1.0998E-02 | 2.5494E-03 | 2.6037E-04 | 2.454E-05 | -3.3092E-05 | 4.0546E-06 | -1.1199E-07 |
| 13 | 9.5557 | -4.9961E-03 | -6.3181E-03 | 4.7215E-04 | -9.9825E-06 | -3.0606E-06 | -8.4127E-07 | 2.4106E-07 |
| 14 | -12.822 | -3.9091E-02 | 6.4859E-04 | 2.8462E-05 | -2.0916E-06 | -6.9432E-07 | 1.9602E-07 | 7.8596E-08 |
| 15 | -5.6932 | -4.2377E-02 | 5.7745E-03 | -3.8108E-04 | -6.0711E-06 | 1.1476E-06 | 1.5147E-07 | -1.2644E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.884 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.515 | mm | 0.0361 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.979 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.176 | mm | 0.0654 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.902 | mm | 0.127 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.876 | mm | 0.039 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -40.422 | mm | 0.323 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.255 | mm | 0.034 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element4` (calculated 16.041): printed 15.902 against 16.041 from the table,
  about 1% off on a high-dispersion element, as if f was computed at another wavelength than the d
  line.
- **Doubtful value** `f_element7` (calculated -4.29207): printed -4.255 against -4.292 from the
  table, about 1% off on a high-dispersion element, as if f was computed at another wavelength than
  the d line.
