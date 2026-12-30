# Camera lens on a curved detector, second version, 1.55 mm, f/1.3

- lens: US8599301B2/vga-o1
- source: US8599301B2
- example: System VGA_O1, tables 39 and 40 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.55
- f_number: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. Seven layers on a curved detector.
From the patent "Arrayed imaging systems having improved alignment and associated methods".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent counts the object as surface 1, so its surface numbers are one higher.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.86985 | 0.26457 | 1.37 / 92 | stop, element 1, asphere |
| 2 | 0.69585 | 0.49044 | 1.62 / 32 | cemented, element 2, asphere |
| 3 | 0.59384 | 0.09378 | 1.37 / 92 | cemented, element 3, asphere |
| 4 | 1.07192 | 0.35286 | 1.62 / 32 | cemented, element 4, asphere |
| 5 | 1.89355 | 0.68279 | 1.37 / 92 | cemented, element 5, asphere |
| 6 | -1.2097 | 0.14803 | 1.62 / 32 | cemented, element 6, asphere |
| 7 | -54.165 | 0.19532 | 1.37 / 92 | cemented, element 7, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.25E-01 | -4.318E-01 | 6.808E-01 | -2.055E-02 |
| 2 | 0 | 0 | -1.061E+00 | 3.197E-01 | 5.032E-01 | -5.994E+00 |
| 3 | 0 | 4.526E-01 | -2.59E+00 | -6.733E+00 | 3.026E+01 | -6.137E+01 |
| 4 | 0 | 8.957E-01 | -1.11E+00 | -1.19E+00 | -6.586E-01 | -5.121E+01 |
| 5 | 0 | 0 | 1.001E+00 | 1.147E+01 | -6.845E+01 | 1.049E+02 |
| 6 | 0 | 0 | -7.732E+00 | 3.918E+01 | -1.058E+02 | 1.209E+02 |
| 7 | 0 | 5.053E-01 | -3.366E-01 | -3.796E+00 | 1.064E+01 | -8.267E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in air | object at infinity | 1.55 | mm | 0.02 | printed | System VGA_O1, tables 39 and 40 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0.19532 | mm | 0.01 | printed | System VGA_O1, tables 39 and 40 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.37. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- Beams from the middle of the picture to 0.7 of the field meet within 0.0026 mm (rms), with 70
  percent of the aperture. Rays at the rim of the aperture run off toward the corners of the
  picture, where the steep surfaces cut the beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
