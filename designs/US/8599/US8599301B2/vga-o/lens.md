# Camera lens on a curved detector, 1.5 mm, f/1.3

- lens: US8599301B2/vga-o
- source: US8599301B2
- example: System VGA_O, tables 37 and 38 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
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
| 1 | 0.87115 | 0.2628 | 1.37 / 92 | stop, element 1, asphere |
| 2 | 0.69471 | 0.49072 | 1.62 / 32 | cemented, element 2, asphere |
| 3 | 0.59367 | 0.09297 | 1.37 / 92 | cemented, element 3, asphere |
| 4 | 1.07164 | 0.3541 | 1.62 / 32 | cemented, element 4, asphere |
| 5 | 1.8602 | 0.68 | 1.37 / 92 | cemented, element 5, asphere |
| 6 | -1.1947 | 0.14803 | 1.62 / 32 | cemented, element 6, asphere |
| 7 | 43.6942 | 0.19416 | 1.37 / 92 | cemented, element 7, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.251E-01 | -4.312E-01 | 6.812E-01 | -2.185E-02 |
| 2 | 0 | 0 | -1.058E+00 | 3.286E-01 | 5.144E-01 | -5.988E+00 |
| 3 | 0 | 4.507E-01 | -2.593E+00 | -6.754E+00 | 3.026E+01 | -6.112E+01 |
| 4 | 0 | 8.961E-01 | -1.116E+00 | -1.168E+00 | -6.283E-01 | -5.11E+01 |
| 5 | 0 | 0 | 1.013E+00 | 1.146E+01 | -6.849E+01 | 1.049E+02 |
| 6 | 0 | 0 | -7.726E+00 | 3.923E+01 | -1.057E+02 | 1.21E+02 |
| 7 | 0 | 5.406E-01 | -4.182E-01 | -3.808E+00 | 1.073E+01 | -8.11E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the focus from the last surface | object at infinity | 0.19416 | mm | 0.011 | printed | System VGA_O, tables 37 and 38 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.37. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- The printed focal length, 1.5 mm, is a round value: the table gives 1.565 mm. The picture is sharp
  at the printed distance, so the table is right.
- Beams from the middle of the picture to 0.7 of the field meet within 0.0024 mm (rms), with 70
  percent of the aperture. Rays at the rim of the aperture run off toward the corners of the
  picture, where the steep surfaces cut the beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
