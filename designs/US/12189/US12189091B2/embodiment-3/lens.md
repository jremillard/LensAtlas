# Wide-angle lens, 7 elements, 1.3 mm, f/2.3

- lens: US12189091B2/embodiment-3
- source: US12189091B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: 2.3
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and photographing module". It has 7
elements and 10 aspheric surfaces. The focal length is 1.3 mm at f/2.3, with a half field of 90
degrees.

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
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.27 | 1.079 | 1.773 / 49.6 | element 1 |
| 2 | 3.423 | 0.406 | air |  |
| 3 | 2.736 | 0.485 | 1.544 / 56 | element 2, asphere |
| 4 | 0.808 | 0.765 | air | asphere |
| 5 | -148.327 | 0.93 | 1.661 / 20.4 | element 3, asphere |
| 6 | -4.301 | 0.044 | air | asphere |
| 7 | infinity | -0.004 | air | stop |
| 8 | 2.034 | 0.591 | 1.544 / 56 | element 4, asphere |
| 9 | -1.039 | 0.035 | air | asphere |
| 10 | -51.353 | 0.373 | 1.661 / 20.4 | element 5, asphere |
| 11 | 1.32 | 0.173 | air | asphere |
| 12 | 5.372 | 1.105 | 1.729 / 54.7 | element 6 |
| 13 | -1.82 | 0.157 | air |  |
| 14 | 5.964 | 0.594 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.608 | 0.253 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -3.2249 | -1.5218E-02 | -1.0955E-03 | -7.9765E-04 | 4.792E-04 | -4.8326E-05 | -4.1473E-07 |
| 4 | -0.69428 | 6.1062E-02 | 5.2272E-02 | -1.1393E-01 | 2.7182E-01 | -2.6718E-01 | 4.0448E-03 |
| 5 | -99.914 | -7.9839E-02 | 1.4911E-03 | 2.3922E-01 | 2.3922E-01 | -1.3288E-01 | 3.7896E-02 |
| 6 | 30.208 | -2.2977E-01 | 1.1354E+00 | -2.6922E+00 | 4.1444E+00 | -9.456E-01 | 1.2248E+00 |
| 8 | -24.681 | 4.7306E-02 | 9.4893E-02 | -7.7213E-01 | 6.5691E-01 | -1.7899E-01 | 1.1656E-02 |
| 9 | -2.8885 | -9.6327E-02 | -5.8811E-01 | 1.0656E+00 | -1.1027E+00 | -9.395E-02 | 4.5787E-03 |
| 10 | -100.28 | -3.1486E-01 | 1.648E-01 | -2.2585E-01 | 3.4615E-01 | -2.198E-01 | 0 |
| 11 | -9.6943 | 1.4157E-02 | 3.3176E-02 | -2.679E-03 | -9.9388E-04 | -8.2421E-03 | 0 |
| 14 | -132.05 | -1.875E-01 | -1.6093E-02 | 3.6966E-02 | -1.2425E-02 | 4.5387E-04 | 0 |
| 15 | -7.1311 | -1.0602E-01 | 2.9569E-02 | -6.5776E-03 | 6.3227E-04 | -1.0212E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.5 | mm | 0.076 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.63 | mm | 0.053 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.35 | mm | 0.0108 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.93 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful values** `f_element3` (calculated 6.68394), `f_element7` (calculated -3.52181): element
  focal lengths computed at about 546 nm, not with the d-line index 1.661/20.4.
