# Miniature camera lens, 8 elements, 8.081 mm, f/2.4

- lens: US11892603B2/embodiment-2
- source: US11892603B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.081
- f_number: 2.4
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 8.081 mm at f/2.4, with a
half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.443 | air | stop in the patent, stop |
| 2 | 3.222 | 0.566 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 14.507 | 0.14 | air | 2 in the patent, asphere |
| 4 | 6.177 | 0.232 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 3.818 | 0.377 | air | 4 in the patent, asphere |
| 6 | 3.701 | 0.841 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 11.952 | 0.791 | air | 6 in the patent, asphere |
| 8 | -7.416 | 0.73 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | -171.152 | 0.07 | air | 8 in the patent, asphere |
| 10 | 2.866 | 0.271 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 3.124 | 0.811 | air | 10 in the patent, asphere |
| 12 | -10.151 | 0.452 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -9.44 | 0.377 | air | 12 in the patent, asphere |
| 14 | -8.57 | 0.567 | 1.661 / 20.53 | 13 in the patent, element 7, asphere |
| 15 | -5.906 | 0.884 | air | 14 in the patent, asphere |
| 16 | -10.404 | 0.258 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 6.189 | 0.3 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.599 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.23194 | -1.8567E-03 | -3.4157E-04 | 2.5147E-04 | 1.6182E-05 | -1.8348E-04 | 1.6644E-04 | -7.1167E-05 |
| 3 | 53.684 | -1.5928E-03 | -5.7468E-03 | 1.0821E-02 | -1.0308E-02 | 6.0341E-03 | -2.2278E-03 | 5.0463E-04 |
| 4 | -2.3344 | 3.4026E-03 | -1.434E-02 | 2.3846E-02 | -2.2421E-02 | 1.3326E-02 | -5.114E-03 | 1.2404E-03 |
| 5 | -0.75307 | 2.0653E-03 | -1.2786E-02 | 2.0219E-02 | -1.8265E-02 | 1.0613E-02 | -3.9752E-03 | 9.3381E-04 |
| 6 | 0.66764 | -4.1869E-03 | -1.8521E-03 | 4.1317E-03 | -1.9467E-03 | 4.7956E-04 | 1.1151E-04 | -1.1674E-04 |
| 7 | -21.71 | -1.1861E-02 | -1.1701E-03 | 3.285E-03 | -1.4315E-03 | 6.79E-04 | -2.7163E-04 | 8.0981E-05 |
| 8 | 2.0403 | 7.3425E-03 | -1.4947E-02 | 1.5492E-02 | -1.2528E-02 | 9.1153E-03 | -4.9573E-03 | 1.7135E-03 |
| 9 | 99 | -1.5389E-02 | -1.3733E-03 | 2.2436E-02 | -3.8363E-02 | 3.6198E-02 | -2.0188E-02 | 6.6761E-03 |
| 10 | -18.708 | 1.3113E-02 | -9.282E-02 | 1.3725E-01 | -1.4319E-01 | 1.0173E-01 | -4.6176E-02 | 1.2801E-02 |
| 11 | -23.474 | 4.4379E-02 | -1.0829E-01 | 1.4039E-01 | -1.2894E-01 | 8.3137E-02 | -3.5225E-02 | 9.3024E-03 |
| 12 | 25.143 | 5.7089E-03 | -2.7819E-02 | 1.7127E-02 | -4.8787E-03 | -6.4715E-04 | 3.1185E-04 | 2.8679E-04 |
| 13 | 17.009 | 1.6467E-02 | -4.356E-02 | 2.5173E-02 | -7.0227E-03 | -1.6067E-04 | 5.3815E-04 | -7.2593E-05 |
| 14 | 17.057 | -7.285E-03 | -3.3362E-02 | 1.9667E-02 | -1.0867E-02 | 6.6712E-03 | -3.2596E-03 | 9.936E-04 |
| 15 | 4.6907 | -1.0219E-02 | -1.5074E-02 | 8.0531E-03 | -3.1932E-03 | 1.198E-03 | -3.7333E-04 | 7.6564E-05 |
| 16 | 13.755 | -6.6382E-02 | 3.0467E-02 | -1.2079E-02 | 3.9728E-03 | -9.0775E-04 | 1.2786E-04 | -9.3858E-06 |
| 17 | -37.809 | -5.4015E-02 | 2.5998E-02 | -1.0655E-02 | 3.3552E-03 | -7.7525E-04 | 1.2421E-04 | -1.2933E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.5883E-05 | -1.4661E-06 |
| 3 | -6.2599E-05 | 3.0412E-06 |
| 4 | -1.7404E-04 | 1.0727E-05 |
| 5 | -1.2807E-04 | 7.9649E-06 |
| 6 | 3.0088E-05 | -2.7667E-06 |
| 7 | -1.8778E-05 | 1.9253E-06 |
| 8 | -3.3699E-04 | 2.8567E-05 |
| 9 | -1.2181E-03 | 9.4475E-05 |
| 10 | -1.9742E-03 | 1.285E-04 |
| 11 | -1.3869E-03 | 8.8743E-05 |
| 12 | -1.628E-04 | 2.3446E-05 |
| 13 | -1.5141E-05 | 3.2477E-06 |
| 14 | -1.6727E-04 | 1.2013E-05 |
| 15 | -8.8231E-06 | 4.4008E-07 |
| 16 | 2.153E-07 | 5.9265E-09 |
| 17 | 7.8557E-07 | -2.1077E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.081 | mm | 0.0323 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.0 deg | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
