# Phone camera lens of two aspheric plastic lenses with the stop in front, 3.33 mm, f/2.88, example 1

- lens: US6813100B2/example-1
- source: US6813100B2
- example: Example 1 in text.md
- type: phone camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Konica Corporation from the patent "Miniature image-capturing lens,
image-capturing unit and mobile terminal provided therewith". It has 2 elements and 4 aspheric
surfaces. The focal length is 3.33 mm at f/2.88.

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
| 2 | 5.535 | 1.8 | 1.5304 / 56 | element 1, asphere |
| 3 | -1.244 | 0.76 | air | asphere |
| 4 | -0.596 | 0.84 | 1.583 / 30 | element 2, asphere |
| 5 | -0.937 | 1.828 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 13.914 | -4.5066E-02 | -1.8455E-01 | 5.2288E-01 | -1.1091E+00 | 5.9917E-01 |
| 3 | -0.1891 | 1.635E-02 | -6.6837E-03 | -6.5469E-03 | 1.0152E-02 | -3.5563E-03 |
| 4 | -1.0951 | -1.0713E-01 | 9.0885E-02 | 3.7602E-02 | -1.572E-02 | -7.4732E-03 |
| 5 | -1.0922 | -1.719E-03 | 1.4672E-02 | 5.4838E-03 | 1.7923E-03 | -1.1065E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.828 | mm | 0.01 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
