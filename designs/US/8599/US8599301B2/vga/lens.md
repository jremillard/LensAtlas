# Camera lens molded in seven layers, 1.5 mm, f/1.3

- lens: US8599301B2/vga
- source: US8599301B2
- example: System VGA, tables 3 and 4 in text.md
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
1.62) are molded on top of each other, straight on the detector. Seven layers. From the patent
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8531869 | 0.2778449 | 1.37 / 92 | stop, element 1, asphere |
| 2 | 0.7026177 | 0.4992371 | 1.62 / 32 | cemented, element 2, asphere |
| 3 | 0.5827148 | 0.1476905 | 1.37 / 92 | cemented, element 3, asphere |
| 4 | 1.07797 | 0.3685015 | 1.62 / 32 | cemented, element 4, asphere |
| 5 | 2.012126 | 0.6051814 | 1.37 / 92 | cemented, element 5, asphere |
| 6 | -0.93657 | 0.1480326 | 1.62 / 32 | cemented, element 6, asphere |
| 7 | 4.371518 | 0.1848199 | 1.37 / 92 | cemented, element 7, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.2E-01 | -4.457E-01 | 6.385E-01 | -1.168E-01 |
| 2 | 0 | 0 | -1.103E+00 | 1.747E-01 | 5.534E-01 | -4.64E+00 |
| 3 | 0 | 3.551E-01 | -2.624E+00 | -5.929E+00 | 3.03E+01 | -6.379E+01 |
| 4 | 0 | 8.519E-01 | -9.265E-01 | -1.117E+00 | -1.843E+00 | -5.439E+01 |
| 5 | 0 | 0 | 1.063E+00 | 1.111E+01 | -7.331E+01 | 1.091E+02 |
| 6 | 0 | 0 | -7.291E+00 | 3.995E+01 | -1.06E+02 | 1.164E+02 |
| 7 | 0 | 5.467E-01 | -6.08E-01 | -3.59E+00 | 1.031E+01 | -7.759E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the focus from the last surface | object at infinity | 0.1848199 | mm | 0.014 | printed | System VGA, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.37. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- The printed focal length, 1.5 mm, is a round value: the table gives 1.563 mm. The picture is sharp
  at the printed distance, so the table is right.
- Beams from the middle of the picture to 0.7 of the field meet within 0.0012 mm (rms), with 70
  percent of the aperture. Rays at the rim of the aperture run off toward the corners of the
  picture, where the steep surfaces cut the beam.
- Total length from surface 1 to the detector: 2.25 printed, 2.231 in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
