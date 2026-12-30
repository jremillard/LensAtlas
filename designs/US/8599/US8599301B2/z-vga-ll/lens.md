# Fast zoom lens with a molded rear group, 1.7 to 3.4 mm, f/1.9

- lens: US8599301B2/z-vga-ll
- source: US8599301B2
- example: System Z_VGA_LL, tables 23 to 25 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. A zoom of three groups; only the
middle one moves. The rear group is a stack of seven layers on the detector. From the patent
"Arrayed imaging systems having improved alignment and associated methods".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent counts the object as surface 1, so its surface numbers are one higher.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.88.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 3.36 | 1.9 | 14.5 | 3.095902 | 0.04882453 |
| 2 | 1.68 | 1.9 | 31 | 0.1097721 | 3.03466 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.01981 | 0.3053034 | 1.481 / 60.131 | element 1, asphere |
| 2 | infinity | 0.2643123 | 1.525 / 62.558 | cemented, element 2 |
| 3 | infinity | 0.2489378 | 1.481 / 60.131 | cemented, element 3 |
| 4 | -6.841404 | d4 | air | asphere |
| 5 | -3.589125 | 0.02 | 1.481 / 60.131 | element 4, asphere |
| 6 | infinity | 0.4 | 1.525 / 62.558 | cemented, element 5 |
| 7 | infinity | 0.02 | 1.481 / 60.131 | cemented, element 6 |
| 8 | 5.261591 | d8 | air | asphere |
| 9 | 0.8309022 | 0.6992978 | 1.37 / 92 | stop, element 7, asphere |
| 10 | 7.037158 | 0.4 | 1.62 / 32 | cemented, element 8, asphere |
| 11 | 0.6283516 | 0.5053543 | 1.37 / 92 | cemented, element 9, asphere |
| 12 | -4.590466 | 0.6746035 | 1.62 / 32 | cemented, element 10, asphere |
| 13 | -0.9448569 | 0.5489904 | 1.37 / 92 | cemented, element 11, asphere |
| 14 | 36.82564 | 0.1480326 | 1.62 / 32 | cemented, element 12, asphere |
| 15 | 3.515415 | 0.5700821 | 1.37 / 92 | cemented, element 13, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -2.192E-03 | -1.882E-03 | 1.028E-03 | -9.061E-05 |
| 4 | 0 | 0 | -3.323E-03 | 1.121E-04 | 8.006E-04 | -8.886E-05 |
| 5 | 0 | 0 | 2.534E-02 | -1.669E-04 | -2.207E-04 | -2.233E-05 |
| 8 | 0 | 0 | 3.035E-03 | 2.305E-02 | -2.656E-03 | 1.501E-03 |
| 9 | 0 | 0 | -7.564E-02 | -1.525E-01 | 2.919E-01 | -4.144E-01 |
| 10 | 0 | 0 | 6.611E-01 | -1.267E+00 | 6.86E+00 | -1.286E+01 |
| 11 | 0 | -9.991E-01 | 1.145E+00 | -4.218E+00 | 2.114E+01 | -3.456E+01 |
| 12 | 0 | -2.285E-01 | -4.463E-01 | -2.304E+00 | 8.371E+00 | -1.833E+01 |
| 13 | 0 | 0 | -7.106E-01 | -1.277E+00 | 5.748E+00 | -6.939E+00 |
| 14 | 0 | 0 | -1.852E+00 | 3.752E+00 | -2.818E+00 | 9.606E-01 |
| 15 | 0 | 4.195E-01 | 1.774E-01 | -8.167E-01 | 1.6E+00 | -1.214E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ftele | focal length in air | position tele, object at infinity | 3.36 | mm | 0.02 | printed | System Z_VGA_LL, tables 23 to 25 in text.md |
| image | distance of the focus from the last surface | position tele, object at infinity | 0.5700821 | mm | 0.012 | printed | System Z_VGA_LL, tables 23 to 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.37. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- The printed focal length (wide), 1.68 mm, is a round value: the table gives 1.724 mm. The picture
  is sharp at the printed distance, so the table is right.
- Beams from the middle of the picture to 0.7 of the field meet within 0.0028 mm (rms), with 70
  percent of the aperture, in every position. Rays at the rim of the aperture run off toward the
  corners of the picture, where the steep surfaces cut the beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
