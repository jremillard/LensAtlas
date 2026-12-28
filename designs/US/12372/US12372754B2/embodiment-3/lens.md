# Wide-angle lens, 6 elements, 0.56 mm, f/2.25

- lens: US12372754B2/embodiment-3
- source: US12372754B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.56
- f_number: 2.25
- half_field_deg: 104.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and a photographing module". It has 6
elements and 10 aspheric surfaces. The focal length is 0.56 mm at f/2.25, with a half field of 104.2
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
- Half field: 104.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.205 | 0.599 | 1.804 / 46.5 | element 1 |
| 2 | 0.929 | 0.987 | air |  |
| 3 | -1.83 | 0.45 | 1.544 / 56 | element 2, asphere |
| 4 | 11.644 | 0.063 | air | asphere |
| 5 | 48.596 | 0.508 | 1.671 / 19.2 | element 3, asphere |
| 6 | -1.587 | 0.244 | air | asphere |
| 7 | infinity | -0.008 | air | stop |
| 8 | 0.974 | 0.501 | 1.544 / 56 | element 4, asphere |
| 9 | -0.686 | 0.08 | air | asphere |
| 10 | -0.374 | 0.263 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.217 | 0.033 | air | asphere |
| 12 | 0.781 | 0.529 | 1.544 / 56 | element 6, asphere |
| 13 | 6.416 | 0.319 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.9454 | -2.9584E-02 | 4.0036E-02 | 1.1027E-02 | -2.6033E-02 | -1.339E-02 | 8.7168E-05 | -3.0969E-02 |
| 4 | -99.802 | -1.0701E-01 | -1.7851E-01 | -2.2414E-01 | 5.6455E-02 | 1.6112E-02 | -6.6946E-02 | 1.6634E-01 |
| 5 | -49.085 | 7.946E-02 | -6.1443E-02 | -1.1873E-02 | -1.1873E-02 | 1.8213E-01 | 2.406E-01 | -2.046E+00 |
| 6 | -14.001 | -1.0936E-01 | 5.094E-01 | 5.8307E-02 | 7.4341E-01 | 1.985E+00 | -6.9086E+00 | -8.8302E+00 |
| 8 | -32.569 | 3.6013E+00 | -4.1121E+01 | 3.0725E+02 | -1.5098E+03 | 2.6493E+03 | -1.3975E+04 | 2.0953E+04 |
| 9 | -5.5802 | -4.0295E+00 | 1.7463E+01 | -8.9997E+01 | 1.7991E+02 | -1.2667E+02 | -1.1681E+03 | 2.8033E+03 |
| 10 | -4.2783 | -5.1224E+00 | 5.7462E+01 | -3.5089E+02 | 8.6383E+02 | -1.7042E+02 | -5.7153E+01 | 2.5812E+02 |
| 11 | -11.665 | 9.2465E-01 | 5.9229E+00 | -2.6681E+01 | 2.5982E+01 | 1.9945E+01 | 2.2944E+02 | -3.5149E+02 |
| 12 | -3.2162 | -3.9228E-01 | 3.3962E+00 | -1.1342E+01 | 1.9E+01 | -5.8409E+00 | -3.3914E+01 | 4.0052E+01 |
| 13 | -99.807 | 1.4038E-01 | -4.3512E-01 | 2.9703E+00 | -2.3991E+00 | -8.3769E+00 | 7.7273E+00 | 5.1616E+00 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -2.5949E-03 | 0 |
| 4 | 4.5795E-01 | 0 |
| 5 | -1.2971E+00 | 0 |
| 6 | -3.1474E+00 | 0 |
| 8 | 3.5251E+04 | 0 |
| 9 | 6.4678E+02 | 0 |
| 10 | 1.0726E+03 | 0 |
| 11 | 4.4141E+00 | 0 |
| 12 | -2.6468E-01 | -1.9879E-01 |
| 13 | -1.229E+00 | -5.832E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.56 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.83 | mm | 0.00664 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.93 | mm | 0.00744 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 2.29968): printed 2.28 vs 2.300 from the table (likely
  other wavelength for the high-dispersion index).
