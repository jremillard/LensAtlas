# Phone camera lens of two aspheric plastic lenses with the stop in front, 3.57 mm, f/2.88, example 3

- lens: US6813100B2/example-3
- source: US6813100B2
- example: Example 3 in text.md
- type: phone camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Konica Corporation from the patent "Miniature image-capturing lens,
image-capturing unit and mobile terminal provided therewith". It has 2 elements and 4 aspheric
surfaces. The focal length is 3.57 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.24.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 6.023 | 1.9 | 1.5304 / 56 | element 1, asphere |
| 3 | -1.333 | 0.8 | air | asphere |
| 4 | -0.639 | 0.83 | 1.583 / 30 | element 2, asphere |
| 5 | -1 | 2.005 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 13.914 | -4.2387E-02 | -9.6265E-02 | 2.163E-01 | -4.8606E-01 | 2.7867E-01 |
| 3 | -0.15172 | 1.3267E-02 | -4.7057E-03 | -4.887E-04 | 5.449E-03 | -1.654E-03 |
| 4 | -1.1003 | -8.2518E-02 | 7.2908E-02 | 2.6898E-02 | -1.068E-02 | -4.6501E-03 |
| 5 | -1.092 | 6.6646E-05 | 1.3325E-02 | 4.3334E-03 | 1.0348E-03 | -7.217E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 2.005 | mm | 0.01 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
