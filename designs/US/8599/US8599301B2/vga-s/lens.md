# Wide camera lens on one glass wafer, 0.98 mm, f/2.2

- lens: US8599301B2/vga-s
- source: US8599301B2
- example: System VGA_S, tables 17 and 18 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. One lens: a front and a rear face
molded on a plate, and a cover plate over the detector. From the patent "Arrayed imaging systems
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
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04867617 | air |  |
| 2 | 0.7244954 | 0.05659412 | 1.481 / 60.131 | element 1, asphere |
| 3 | infinity | 0 | 1.481 / 60.131 | cemented, element 2 |
| 4 | infinity | 0.7 | 1.525 / 62.558 | stop, cemented, element 3 |
| 5 | infinity | 0.1439282 | 1.481 / 60.131 | cemented, element 4 |
| 6 | -0.1636462 | 0.296058 | air | asphere |
| 7 | infinity | 0.4 | 1.525 / 62.558 | element 5 |
| 8 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 2 | 1.438326 | -1.275E-01 | -9.764E-01 | 8.386E-01 | -2.114E+01 |
| 6 | -1.367766 | 2.33E+00 | -6.933E+00 | 1.949E+01 | -2.096E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in air | object at infinity | 0.98 | mm | 0.02 | printed | System VGA_S, tables 17 and 18 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0.04 | mm | 0.091 | printed | System VGA_S, tables 17 and 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from the middle of the picture to 0.7 of the field meet within 0.0096 mm (rms), with 70
  percent of the aperture. Rays at the rim of the aperture run off toward the corners of the
  picture, where the steep surfaces cut the beam.
- Table 17 marks two stops, the first plane in the air and the front of the glass plate. Table 18
  marks the plate, so the stop is there.
- Abbe numbers in table 17 are in the wrong rows (32.000 and 92.000 for the materials of index 1.481
  and 1.525). The table here has 60.131 and 62.558, which the patent prints for the same two
  materials in tables 20 to 33.
- The focus on the axis lies 0.07 mm behind the printed image plane, which suits the middle of the
  field.
- The version VGA_S_WFC adds a phase pattern to surface 2, a sum of B_i times powers 3, 5, 7 and 9
  of x and y: B3 = 6.546E-03, B5 = 2.988E-03, B7 = -7.252E-03, B9 = 7.997E-03.
- The table was read by an AI from the text of the patent and traced before it was taken.
