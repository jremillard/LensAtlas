# Zoom lens, 7 elements, 3.12 to 7.74 mm, f/2.81 to 4.92

- lens: US8503090B2/example-1
- source: US8503090B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 3.12 to 7.74
- f_number: 2.81 to 4.92
- half_field_deg: 37.66 to 16.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system, and imaging apparatus
incorporating the same". It has 7 elements and 9 aspheric surfaces. The focal length is 3.12 to 7.74
mm at f/2.81 to 4.92, with a half field of 37.66 to 16.37 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d3 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.12 | 2.81 | 37.665 | infinity | 2.83 | 0.48 |
| 2 | 3.4 | 2.98 | 34.16 | 99.84 | 2.6 | 0.72 |
| 3 | 7.96 | 4.97 | 15.925 | infinity | 0.2 | 3.12 |
| 4 | 7.74 | 4.92 | 16.37 | 543.6 | 0.3 | 3.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 284.077 | 0.3 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 3.822 | 0.28 | 1.63387 / 23.38 | element 2 |
| 3 | 3.814 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 2.077 | 0.76 | 1.59201 / 67.02 | element 3, asphere |
| 6 | -24.1 | 0.1 | air | asphere |
| 7 | 2.224 | 0.56 | 1.834 / 37.16 | element 4 |
| 8 | -9.331 | 0.21 | 1.61 / 25.6 | element 5 |
| 9 | 1.619 | 0.78 | air | asphere |
| 10 | -2.35 | 0.27 | 1.54454 / 55.9 | element 6, asphere |
| 11 | -17868.043 | d11 | air | asphere |
| 12 | -5.803 | 1.42 | 1.54454 / 55.9 | element 7, asphere |
| 13 | -1.777 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -3.27261E-02 | 7.5929E-03 | -4.42538E-04 | -6.8451E-05 |
| 3 | -1 | -4.0332E-02 | 1.1049E-02 | -3.3601E-04 | -3.2602E-04 |
| 5 | 0 | -2.68318E-02 | -2.49567E-02 | 7.31686E-03 | -1.52062E-02 |
| 6 | 0 | -4.27094E-02 | -2.02273E-02 | 1.03398E-03 | -7.25287E-03 |
| 9 | 0 | 7.35129E-02 | 8.47754E-04 | 7.68574E-02 | 0 |
| 10 | 0 | -1.44219E-01 | 8.68545E-03 | 1.08777E-01 | -1.083E-01 |
| 11 | -1 | -6.9929E-02 | 8.61586E-02 | -1.22815E-02 | -6.7305E-03 |
| 12 | 0 | -2.97803E-02 | 9.93186E-03 | -1.40598E-03 | -4.49689E-07 |
| 13 | -0.491 | 5.60354E-03 | 1.33571E-03 | 3.98382E-04 | -7.33348E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.12 | mm | 0.0125 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 0.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.665 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 3.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 0.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.16 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 7.96 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 0.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.925 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 7.74 | mm | 0.031 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power | position 4 | 0.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 16.37 deg, position 4 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- Positions 2 and 4 are close-up states. Their object distances are not printed; 99.8 and 543.6 mm
  from surface 1 keep the image at the printed place.
- **Doubtful values** `bf_2` (calculated 0.785803), `bf_4` (calculated 0.790668): this position is
  focused on a close object; the printed BF 0.90 is met with the object distance, the calculated
  value is for an object at infinity.
