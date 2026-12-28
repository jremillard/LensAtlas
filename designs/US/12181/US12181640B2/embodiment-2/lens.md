# Miniature camera lens, 8 elements, 7.681 mm, f/1.97

- lens: US12181640B2/embodiment-2
- source: US12181640B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.681
- f_number: 1.97
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 7.681 mm at f/1.97, with a half field
of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.675 | air | stop in the patent, stop |
| 2 | 2.878 | 0.996 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 12.912 | 0.051 | air | 2 in the patent, asphere |
| 4 | 7.593 | 0.219 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 4.303 | 0.305 | air | 4 in the patent, asphere |
| 6 | 8.806 | 0.377 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 13.661 | 0.424 | air | 6 in the patent, asphere |
| 8 | -13.641 | 0.549 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -13.877 | 0.236 | air | 8 in the patent, asphere |
| 10 | 433.551 | 0.279 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 1302.288 | 0.369 | air | 10 in the patent, asphere |
| 12 | -20.871 | 0.335 | 1.5876 / 29.04 | 11 in the patent, element 6, asphere |
| 13 | -18.883 | 0.743 | air | 12 in the patent, asphere |
| 14 | 3.156 | 0.743 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 4.174 | 1.228 | air | 14 in the patent, asphere |
| 16 | -11.056 | 0.842 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 5.992 | 0.285 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.576 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27664 | 7.9158E-04 | -1.7741E-03 | 5.269E-03 | -6.1163E-03 | 3.9298E-03 | -1.5221E-03 | 3.5189E-04 |
| 3 | 6.4365 | -9.0276E-03 | 1.4585E-02 | -1.9206E-02 | 1.6132E-02 | -8.7582E-03 | 3.0739E-03 | -6.7587E-04 |
| 4 | 5.8378 | -1.2657E-02 | 2.3764E-02 | -3.5347E-02 | 3.3705E-02 | -2.0122E-02 | 7.6693E-03 | -1.8141E-03 |
| 5 | -6.973 | 6.5631E-03 | 2.0367E-02 | -4.414E-02 | 5.496E-02 | -4.1577E-02 | 1.9751E-02 | -5.7235E-03 |
| 6 | 6.2092 | -3.9119E-03 | 2.2272E-03 | -7.4167E-03 | 1.1354E-02 | -1.0267E-02 | 5.8416E-03 | -1.9628E-03 |
| 7 | 53.712 | -9.7379E-03 | 3.6393E-03 | -7.7528E-03 | 7.4487E-03 | -4.9277E-03 | 2.2404E-03 | -6.2889E-04 |
| 8 | 17.748 | -1.7278E-02 | -8.9801E-04 | 1.2514E-03 | -3.0485E-03 | 1.3874E-03 | 1.8065E-04 | -3.6408E-04 |
| 9 | 35.156 | -1.8048E-02 | -1.693E-02 | 2.9762E-02 | -2.8551E-02 | 1.6896E-02 | -6.2494E-03 | 1.4051E-03 |
| 10 | -999.72 | -5.9699E-03 | -5.5234E-02 | 6.287E-02 | -4.4976E-02 | 2.1774E-02 | -6.9292E-03 | 1.3683E-03 |
| 11 | 1000 | 1.0432E-02 | -4.6739E-02 | 3.7142E-02 | -1.9646E-02 | 7.156E-03 | -1.7383E-03 | 2.6398E-04 |
| 12 | 20.053 | 1.7751E-02 | -1.2631E-02 | 4.182E-03 | -1.2138E-03 | 2.4113E-04 | -2.9068E-05 | 1.6282E-06 |
| 13 | -492.02 | -1.9833E-02 | 7.1499E-03 | -1.9374E-03 | 2.5643E-04 | -5.3947E-06 | -2.719E-06 | 3.5842E-07 |
| 14 | -6.0354 | -2.6108E-03 | -3.6832E-03 | 6.1838E-04 | -5.6316E-05 | 2.9292E-06 | -2.5193E-08 | -5.8813E-09 |
| 15 | -2.2228 | -7.3552E-04 | -4.4379E-03 | 9.6919E-04 | -1.2444E-04 | 1.0171E-05 | -5.1951E-07 | 1.5859E-08 |
| 16 | -84.165 | -3.2477E-02 | 6.3963E-03 | -8.342E-04 | 7.5447E-05 | -4.5352E-06 | 1.7627E-07 | -4.2581E-09 |
| 17 | -9.0064 | -2.254E-02 | 3.5235E-03 | -4.4659E-04 | 4.201E-05 | -2.6488E-06 | 1.0615E-07 | -2.5867E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.4861E-05 | 2.423E-06 |
| 3 | 8.451E-05 | -4.573E-06 |
| 4 | 2.4198E-04 | -1.3841E-05 |
| 5 | 9.2325E-04 | -6.335E-05 |
| 6 | 3.5873E-04 | -2.719E-05 |
| 7 | 9.4902E-05 | -5.2234E-06 |
| 8 | 1.196E-04 | -1.3017E-05 |
| 9 | -1.752E-04 | 9.3346E-06 |
| 10 | -1.515E-04 | 7.1954E-06 |
| 11 | -2.2605E-05 | 8.4352E-07 |
| 12 | -3.613E-08 | 3.1067E-09 |
| 13 | -1.9298E-08 | 4.0783E-10 |
| 14 | 2.9154E-10 | -4.3314E-12 |
| 15 | -2.6218E-10 | 1.7906E-12 |
| 16 | 5.8305E-11 | -3.4719E-13 |
| 17 | 3.501E-11 | -2.023E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.681 | mm | 0.0307 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.544 | mm | 0.0524 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.261 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.115 | mm | 0.353 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8156.209 | mm | 65.2 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 958.263 | mm | 7.67 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 314.971 | mm | 2.52 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 18.817 | mm | 0.151 | printed | TABLE-US-00005 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -7.115 | mm | 0.0569 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5 deg | 7.15 | mm | 0.143 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -15.4329): element focal lengths computed at about 546
  nm, not d line.
- **Doubtful value** `f_element5` (calculated 969.903): computed at 546 nm (gives 958.2 exactly).
- **Doubtful value** `f_element6` (calculated 317.571): computed at 546 nm (gives about 315).
- **Doubtful value** `ih` (calculated 6.84549): not a file error; 'nan' is a ray-trace failure. A
  robust trace gives 6.85 at 42.5 deg against the printed sensor half diagonal 7.15.
