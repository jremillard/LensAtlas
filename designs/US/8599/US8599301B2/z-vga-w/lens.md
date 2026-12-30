# Zoom lens made on two glass wafers, 2.15 to 4.29 mm

- lens: US8599301B2/z-vga-w
- source: US8599301B2
- example: System Z_VGA_W, tables 20 to 22 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. A zoom of two moving groups, each a
glass plate with molded faces. From the patent "Arrayed imaging systems having improved alignment
and associated methods".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent counts the object as surface 1, so its surface numbers are one higher.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.88.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 4.29 | 5.56 | 12 | 0.044505 | 3.955 |
| 2 | 2.15 | 3.84 | 25 | 1.401871 | 2.591 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.587398 | 0.02 | 1.481 / 60.131 | element 1, asphere |
| 2 | infinity | 0.4 | 1.525 / 62.558 | cemented, element 2 |
| 3 | infinity | 0.02 | 1.481 / 60.131 | cemented, element 3 |
| 4 | 3.530633 | d4 | air | asphere |
| 5 | 1.027796 | 0.193778 | 1.481 / 60.131 | element 4, asphere |
| 6 | infinity | 0.4 | 1.525 / 62.558 | cemented, element 5 |
| 7 | infinity | 0.07304748 | 1.481 / 60.131 | cemented, element 6 |
| 8 | -7.719257 | d8 | air | stop, asphere |
| 9 | infinity | 0.4 | 1.525 / 62.558 | element 7 |
| 10 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.914E-02 | 5.497E-01 | -4.522E+00 | 1.491E+01 | -2.185E+01 | 1.194E+01 |
| 4 | 0 | -1.225E-01 | 1.44E+00 | -1.251E+01 | 5.096E+01 | -9.596E+01 | 6.83E+01 |
| 5 | 0 | -8.855E-02 | 2.33E+00 | -1.467E+01 | 4.557E+01 | -5.141E+01 | 0 |
| 8 | 0 | 4.078E-01 | -2.986E+00 | 3.619E+01 | -1.683E+02 | 2.956E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ftele | focal length in air | position tele, object at infinity | 4.29 | mm | 0.02 | printed | System Z_VGA_W, tables 20 to 22 in text.md |
| fwide | focal length in air | position wide, object at infinity | 2.15 | mm | 0.02 | printed | System Z_VGA_W, tables 20 to 22 in text.md |
| image | distance of the focus from the last surface | position tele, object at infinity | 0.04 | mm | 0.019 | printed | System Z_VGA_W, tables 20 to 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from the middle of the picture to 0.7 of the field meet within 0.0026 mm (rms), with 70
  percent of the aperture, in every position. Rays at the rim of the aperture run off toward the
  corners of the picture, where the steep surfaces cut the beam.
- Misprint in table 22: A8 of surface 9 is printed 3.619. With 36.19 the focus on the axis shrinks
  from 0.178 to 0.002 mm rms at tele and from 0.109 to 0.002 mm at wide. The table here has 36.19.
- In table 20 (tele) the column of the indices is moved by one or two rows. The materials here are
  those of table 21 (wide), the same lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
