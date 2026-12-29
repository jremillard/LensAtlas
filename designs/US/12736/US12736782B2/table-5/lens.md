# Camera lens, 8 elements, 2.008 mm, f/2.2

- lens: US12736782B2/table-5
- source: US12736782B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.008
- f_number: 2.2
- half_field_deg: 94.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Imaging lens comprising seven to nine lenses
having independent resin lens sets and imaging device". It has 8 elements and 8 aspheric surfaces.
The focal length is 2.008 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 700 from surface 1.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.909 | 0.6 | 1.5935 / 67 | element 1 |
| 2 | 3.571 | 1.324 | air |  |
| 3 | 9.143 | 0.403 | 1.5447 / 55.86 | element 2, asphere |
| 4 | 1.623 | 1.504 | air | asphere |
| 5 | 4157.556 | 0.896 | 1.6393 / 23.35 | element 3, asphere |
| 6 | -3.355 | 0.1 | air | asphere |
| 7 | -2.152 | 0.71 | 1.8042 / 46.5 | element 4 |
| 8 | -3.016 | 0.1 | air |  |
| 9 | infinity | 0.101 | air | stop |
| 10 | 3.594 | 1.947 | 1.497 / 81.61 | element 5 |
| 11 | -2.099 | 0.1 | air |  |
| 12 | -3.331 | 0.4 | 1.6393 / 23.35 | element 6, asphere |
| 13 | 4.473 | 0.169 | air | asphere |
| 14 | 4.164 | 2.202 | 1.5447 / 55.86 | element 7, asphere |
| 15 | -2.367 | 0.68 | air | asphere |
| 16 | -3.345 | 0.4 | 1.8697 / 20.02 | element 8 |
| 17 | -5.477 | 0.76 | air |  |
| 18 | infinity | 0.2 | 1.5168 / 64.1983 |  |
| 19 | infinity | 1.605 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.34329E-02 | -1.09093E-02 | 1.02587E-03 | -3.6321E-05 |
| 4 | 0 | 5.78845E-02 | -9.81146E-03 | 1.04755E-02 | -8.19866E-03 |
| 5 | 0 | -2.13395E-02 | 1.61479E-02 | -2.36362E-02 | 6.46186E-03 |
| 6 | 0 | -2.55478E-02 | 3.07277E-03 | -8.5978E-03 | 5.25169E-03 |
| 12 | 0 | -4.93431E-02 | 9.95146E-03 | -3.50929E-03 | -2.65482E-03 |
| 13 | 0 | -4.72026E-02 | 2.24194E-02 | -5.89121E-03 | 5.0064E-04 |
| 14 | 0 | -3.81349E-02 | 7.25573E-03 | -1.0466E-03 | -2.66265E-05 |
| 15 | 0 | 1.13085E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.008 | mm | 0.00803 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.52 | mm | 0.0682 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.692 | mm | 0.0295 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.497 | mm | 0.00999 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  object distance.
- The object surface is curved (radius 700) at distance 700; only the distance is used here. The
  printed maximum image height 3.992 (Table 26) is not reached by a chief ray through the stop
  centre with these surfaces.
- Field: the plots of the patent are labelled up to this angle.
