# Phone camera lens of two aspheric plastic lenses with the stop in front, 3.33 mm, f/2.88, example 6

- lens: US6813100B2/example-6
- source: US6813100B2
- example: Example 6 in text.md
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
| 2 | 9.806 | 1.8 | 1.5304 / 56 | element 1, asphere |
| 3 | -1.182 | 0.92 | air | asphere |
| 4 | -0.613 | 1 | 1.583 / 30 | element 2, asphere |
| 5 | -0.968 | 1.666 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 13.914 | -6.0485E-02 | -1.0336E-01 | 2.6827E-01 | -8.3648E-01 | 5.9917E-01 |
| 3 | -0.52513 | 2.0091E-02 | -1.3309E-02 | -4.869E-03 | 4.9837E-03 | -3.5563E-03 |
| 4 | -1.3516 | -6.1945E-02 | 5.6812E-02 | -7.0749E-03 | -1.1183E-02 | 5.1813E-03 |
| 5 | -1.4172 | 5.413E-03 | 8.6734E-03 | 1.0147E-03 | -6.5257E-04 | 8.5776E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.666 | mm | 0.01 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
