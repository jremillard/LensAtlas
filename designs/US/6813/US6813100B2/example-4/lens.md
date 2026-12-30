# Phone camera lens of two aspheric plastic lenses with the stop in front, 3.27 mm, f/2.88, example 4

- lens: US6813100B2/example-4
- source: US6813100B2
- example: Example 4 in text.md
- type: phone camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Konica Corporation from the patent "Miniature image-capturing lens,
image-capturing unit and mobile terminal provided therewith". It has 2 elements and 4 aspheric
surfaces. The focal length is 3.27 mm at f/2.88.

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
| 2 | 5.536 | 1.85 | 1.5304 / 56 | element 1, asphere |
| 3 | -1.244 | 0.76 | air | asphere |
| 4 | -0.6 | 0.83 | 1.60927 / 26.5 | element 2, asphere |
| 5 | -0.925 | 1.816 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 13.914 | -4.3054E-02 | -1.7146E-01 | 4.9875E-01 | -1.0426E+00 | 5.9917E-01 |
| 3 | -0.23799 | 2.0878E-02 | -4.2744E-03 | -7.0343E-03 | 1.0279E-02 | -3.5563E-03 |
| 4 | -1.0854 | -1.0019E-01 | 9.4376E-02 | 3.2749E-02 | -1.8552E-02 | -4.2261E-03 |
| 5 | -1.0548 | -2.2903E-03 | 1.2737E-02 | 5.5772E-03 | 1.9549E-03 | -1.0871E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.816 | mm | 0.01 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
