# Zoom lens with a focusing layer, tele setting, 3.34 mm, f/1.9

- lens: US8599301B2/z-vga-ll-af-tele
- source: US8599301B2
- example: System Z_VGA_LL_AF at tele, tables 26, 29 and 30 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. A zoom of three groups; the middle
one moves, and a soft layer in front of the rear stack corrects the focus. From the patent "Arrayed
imaging systems having improved alignment and associated methods".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent counts the object as surface 1, so its surface numbers are one higher.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.82221 | 0.5733523 | 1.481 / 60.131 | element 1, asphere |
| 2 | infinity | 0.27 | 1.525 / 62.558 | cemented, element 2 |
| 3 | infinity | 0.06712479 | 1.481 / 60.131 | cemented, element 3 |
| 4 | -14.27353 | 3.220371 | air | asphere |
| 5 | -3.982425 | 0.02 | 1.481 / 60.131 | element 4, asphere |
| 6 | infinity | 0.4 | 1.525 / 62.558 | cemented, element 5 |
| 7 | infinity | 0.02 | 1.481 / 60.131 | cemented, element 6 |
| 8 | 3.61866 | 0.08948048 | air | asphere |
| 9 | infinity | 0.0711205 | 1.43 / 60 | element 7, asphere |
| 10 | infinity | 0.5 | 1.525 / 62.558 | cemented, element 8 |
| 11 | infinity | 0.05 | air |  |
| 12 | 0.8475955 | 0.7265116 | 1.37 / 92 | stop, element 9, asphere |
| 13 | 6.993954 | 0.4 | 1.62 / 32 | cemented, element 10, asphere |
| 14 | 0.6372614 | 0.4784372 | 1.37 / 92 | cemented, element 11, asphere |
| 15 | -4.577195 | 0.6867971 | 1.62 / 32 | cemented, element 12, asphere |
| 16 | -0.9020605 | 0.5944188 | 1.37 / 92 | cemented, element 13, asphere |
| 17 | -3.290065 | 0.1480326 | 1.62 / 32 | cemented, element 14, asphere |
| 18 | 3.024577 | 0.6317016 | 1.37 / 92 | cemented, element 15, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 6.752E-03 | -1.847E-03 | 6.215E-04 | -4.721E-05 | 0 | 0 |
| 4 | 0 | 0 | 5.516E-03 | -8.048E-04 | 6.015E-04 | -6.22E-05 | 0 | 0 |
| 5 | 0 | 0 | 1.164E-02 | 1.137E-03 | -5.261E-04 | 3.999E-05 | 1.651E-05 | -5.484E-06 |
| 8 | 0 | 0 | 3.802E-03 | 4.945E-03 | 1.015E-03 | 7.853E-04 | -1.202E-04 | -1.338E-04 |
| 9 | 0 | 5.908E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | -5.935E-02 | -2.946E-01 | 5.858E-01 | -7.367E-01 | 0 | 0 |
| 13 | 0 | 0 | 7.439E-01 | -1.363E+00 | 6.505E+00 | -1.039E+01 | 0 | 0 |
| 14 | 0 | -9.661E-01 | 1.392E+00 | -4.786E+00 | 2.118E+01 | -2.959E+01 | 0 | 0 |
| 15 | 0 | -2.265E-01 | 2.368E-01 | -2.878E+00 | 8.639E+00 | -1.307E+01 | 0 | 0 |
| 16 | 0 | 0 | -6.562E-02 | -1.303E+00 | 4.23E+00 | -4.684E+00 | 0 | 0 |
| 17 | 0 | 0 | -1.615E+00 | 4.122E+00 | -4.36E+00 | 2.159E+00 | 0 | 0 |
| 18 | 0 | 4.483E-01 | -1.897E-01 | 1.987E-03 | 6.048E-01 | -6.845E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in air | object at infinity | 3.34 | mm | 0.02 | printed | System Z_VGA_LL_AF at tele, tables 26, 29 and 30 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0.6317016 | mm | 0.012 | printed | System Z_VGA_LL_AF at tele, tables 26, 29 and 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.37. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- Beams from the middle of the picture to 0.7 of the field meet within 0.0016 mm (rms), with 70
  percent of the aperture. Rays at the rim of the aperture run off toward the corners of the
  picture, where the steep surfaces cut the beam.
- The curvature of the soft layer (A2 of surface 9) changes with the zoom setting, for which the
  prescription table has no form. So the three settings are three lenses here.
- The index of the first layer is printed 1.48; the same material has 1.481 everywhere else, and the
  table here has 1.481.
- The table was read by an AI from the text of the patent and traced before it was taken.
