# Zoom lens for extended depth of focus, base lens, 1.7 to 3.4 mm, f/1.7

- lens: US8599301B2/z-vga-ll-wfc
- source: US8599301B2
- example: System Z_VGA_LL_WFC, tables 31 to 36 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. A zoom of three groups; the middle
one moves. The stop surface carries a phase pattern that lengthens the depth of focus; software
sharpens the picture. The table holds the round base lens. From the patent "Arrayed imaging systems
having improved alignment and associated methods".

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
| 1 | 3.37 | 1.7 | 14 | 3.216 | 0.051 |
| 2 | 2.471 | 1.7 | 21 | 1.724 | 1.543 |
| 3 | 1.72 | 1.7 | 30 | 0.252 | 3.015 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.5383 | 0.52953 | 1.481 / 60.131 | element 1, asphere |
| 2 | infinity | 0.24435 | 1.525 / 62.558 | cemented, element 2 |
| 3 | infinity | 0.10669 | 1.481 / 60.131 | cemented, element 3 |
| 4 | -9.858 | d4 | air | asphere |
| 5 | -4.2642 | 0.02 | 1.481 / 60.131 | element 4, asphere |
| 6 | infinity | 0.4 | 1.525 / 62.558 | cemented, element 5 |
| 7 | infinity | 0.02 | 1.481 / 60.131 | cemented, element 6 |
| 8 | 4.29918 | d8 | air | asphere |
| 9 | 0.82831 | 0.78696 | 1.37 / 92 | stop, element 7, asphere |
| 10 | -22.058 | 0.4 | 1.62 / 32 | cemented, element 8, asphere |
| 11 | 0.687 | 0.23208 | 1.37 / 92 | cemented, element 9, asphere |
| 12 | 3.14491 | 0.57974 | 1.62 / 32 | cemented, element 10, asphere |
| 13 | -1.1075 | 0.29105 | 1.37 / 92 | cemented, element 11, asphere |
| 14 | -1.3847 | 0.14803 | 1.62 / 32 | cemented, element 12, asphere |
| 15 | 2.09489 | 0.96631 | 1.37 / 92 | cemented, element 13, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 6.371E-03 | -2.286E-03 | 8.304E-04 | -7.019E-05 |
| 4 | 0 | 0 | 4.805E-03 | -3.665E-04 | 5.697E-04 | -6.715E-05 |
| 5 | 0 | 0 | 1.626E-02 | 1.943E-03 | -1.137E-03 | 1.22E-04 |
| 8 | 0 | 0 | 3.98E-03 | 2.42E-02 | -9.816E-03 | 2.263E-03 |
| 9 | 0 | -1.508E-03 | -1.091E-01 | -3.253E-01 | 1.115E+00 | -1.484E+00 |
| 10 | 0 | 0 | 9.101E-01 | -1.604E+00 | 5.812E+00 | -9.733E+00 |
| 11 | 0 | -9.113E-01 | 1.664E+00 | -5.057E+00 | 2.232E+01 | -3.098E+01 |
| 12 | 0 | 1.087E-01 | 4.032E-02 | -2.75E+00 | 9.654E+00 | -1.045E+01 |
| 13 | 0 | 0 | -4.609E-01 | -3.817E-01 | 6.283E+00 | -7.484E+00 |
| 14 | 0 | 0 | -8.859E-01 | 4.156E+00 | -3.681E+00 | 6.75E-01 |
| 15 | 0 | 5.526E-01 | -1.522E-01 | -5.744E-01 | 1.249E+00 | -1.266E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the focus from the last surface | position tele, object at infinity | 0.96631 | mm | 0.028 | printed | System Z_VGA_LL_WFC, tables 31 to 36 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.37. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- The printed focal length (tele), 3.37 mm, is a round value: the table gives 3.437 mm. The picture
  is sharp at the printed distance, so the table is right.
- The printed focal length (wide), 1.72 mm, is a round value: the table gives 1.767 mm. The picture
  is sharp at the printed distance, so the table is right.
- Beams from the middle of the picture to 0.7 of the field meet within 0.0068 mm (rms), with 70
  percent of the aperture, in every position. Rays at the rim of the aperture run off toward the
  corners of the picture, where the steep surfaces cut the beam.
- The front face also has a small extra height that spreads the focus in depth ("oct form",
  eight-sided, equation 3): height = Amp (sum of alpha_i d^i, i = 1 to 9, plus C d^N), with d the
  distance along the nearest of eight directions divided by NR. It belongs to surface 9: Amp =
  1.0672E-03, C = -225.79, N = 11.343, RO = 0.50785, NR = 0.65; alpha = -1.0949, 6.2998, 5.88,
  -14.746, -21.671, -20.584, -11.127, 37.153, 199.5. LensAtlas has no form for it. Without it the
  focus is a little off, by 0.02 mm.
- Misprint in tables 32 and 33: the spaces behind surface 8 are exchanged (3.015 at middle, 1.543 at
  wide), and the wide table repeats the space 1.724 of the middle one. With 1.724 + 1.543 at middle
  and 0.252 + 3.015 at wide the length of the zoom stays constant, 7.992 mm, as at tele, and the
  picture stays in place. The table here has these values.
- The focal length and the half field of the middle position are not printed; they are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
