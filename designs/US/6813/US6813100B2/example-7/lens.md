# Phone camera lens of two aspheric plastic lenses with the stop in front, 2.003 mm, f/2.88, example 7

- lens: US6813100B2/example-7
- source: US6813100B2
- example: Example 7 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.003
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Konica Corporation from the patent "Miniature image-capturing lens,
image-capturing unit and mobile terminal provided therewith". It has 4 elements and 4 aspheric
surfaces. The focal length is 2.003 mm at f/2.88.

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
- Field: image heights up to 1.32.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 4.327 | 1.1 | 1.53175 / 56.6 | element 1, asphere |
| 3 | -0.657 | 0.38 | air | asphere |
| 4 | -0.351 | 0.6 | 1.583 / 30 | element 2, asphere |
| 5 | -0.599 | 0.1 | air | asphere |
| 6 | infinity | 0.3 | 1.51633 / 64.1 | element 3 |
| 7 | infinity | 0.15 | air |  |
| 8 | infinity | 0.4 | 1.51633 / 64.1 | element 4 |
| 9 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -99.999 | -9.64915E-02 | -1.52435E+00 | 1.10733E+01 | -4.79801E+01 | 0 | 0 |
| 3 | -0.373112 | 3.72983E-01 | -3.21133E-02 | -3.4984E-01 | 4.93414E-01 | 0 | 0 |
| 4 | -1.0206 | 7.80649E-01 | 1.46099E+00 | -7.25744E+00 | 1.11634E+01 | -6.78674E+00 | 0 |
| 5 | -1.06921 | 1.66446E-01 | 2.5103E-01 | 1.88264E-01 | -9.49449E-01 | 9.14656E-01 | -2.97099E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.003 | mm | 0.00801 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.54 | mm | 0.01 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two plates are the infrared filter and the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
