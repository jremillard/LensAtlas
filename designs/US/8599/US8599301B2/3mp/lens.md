# Camera lens molded in layers on a glass plate, 4.9 mm, f/2

- lens: US8599301B2/3mp
- source: US8599301B2
- example: System 3 MP, tables 6 and 7 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. For three million pixels: four
layers in front of a glass plate, an air gap, and five layers behind. From the patent "Arrayed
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.81.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.646978 | 0.7431315 | 1.37 / 92 | stop, element 1, asphere |
| 2 | 2.97575 | 0.5756877 | 1.62 / 32 | cemented, element 2, asphere |
| 3 | 1.855751 | 1.06786 | 1.37 / 92 | cemented, element 3, asphere |
| 4 | 3.479259 | 0.2 | 1.62 / 32 | cemented, element 4, asphere |
| 5 | 9.857028 | 0.059 | air | asphere |
| 6 | infinity | 0.2 | 1.52 / 64.2 | element 5 |
| 7 | infinity | 0.23 | air |  |
| 8 | -9.140551 | 1.418134 | 1.62 / 32 | element 6, asphere |
| 9 | -3.892207 | 0.2 | 1.37 / 92 | cemented, element 7, asphere |
| 10 | -3.874526 | 0.1 | 1.62 / 32 | cemented, element 8, asphere |
| 11 | 3.712696 | 1.04 | 1.37 / 92 | cemented, element 9, asphere |
| 12 | -2.743629 | 0.4709611 | 1.62 / 32 | cemented, element 10, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.746E-03 | 1.419E-03 | -1.244E-03 |
| 2 | 0 | 0 | -1.517E-02 | -2.777E-03 | 7.544E-03 |
| 3 | 0 | -1.162E-01 | 1.292E-02 | -3.76E-02 | 5.075E-02 |
| 4 | 0 | 0 | -4.789E-02 | -2.327E-03 | -6.977E-03 |
| 5 | 0 | 0 | -7.803E-03 | -3.196E-03 | 9.558E-04 |
| 8 | 0 | 0 | -3.542E-02 | -4.762E-03 | -1.991E-03 |
| 9 | 0 | 0 | 2.23E-02 | -1.528E-02 | 2.399E-03 |
| 10 | 0 | 0 | -1.41E-02 | 1.866E-03 | 6.69E-04 |
| 11 | 0 | 0 | -1.908E-02 | -2.251E-03 | 4.75E-04 |
| 12 | 0 | 0 | -4.8E-04 | 1.65E-03 | 3.881E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the focus from the last surface | object at infinity | 0.4709611 | mm | 0.03 | printed | System 3 MP, tables 6 and 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.62. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- The printed focal length, 4.91 mm, is a round value: the table gives 5.017 mm. The picture is
  sharp at the printed distance, so the table is right.
- Beams up to 0.6 mm from the middle of the picture meet within 0.0045 mm (rms), with 70 percent of
  the aperture. Rays at the rim of the aperture run off toward the corners of the
  picture, where the steep surfaces cut the beam.
- Total length from surface 1 to the detector: 6.3 printed, 6.305 in the table.
- The field ends at the image point (2.25 mm, 1.69 mm), as printed; the printed field of view of 60
  degrees agrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
