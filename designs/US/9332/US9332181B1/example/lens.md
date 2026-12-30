# Wide face tracking camera lens, 4 elements, 0.97 mm, f/2.4

- lens: US9332181B1/example
- source: US9332181B1
- example: Tables 1 and 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.9655
- f_number: 2.4
- half_field_deg: 63.5
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny wide-angle lens by Amazon for tracking faces and heads in front of a device. The picture is
1.2 mm wide, and its height grows with the angle (F-theta).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0235 | 0.402 | 1.6328 / 23.3444 | element 1 |
| 2 | 0.3734 | 0.05 | air | asphere |
| 3 | 0.4295 | 0.214 | 1.634 / 23.8447 | element 2, asphere |
| 4 | 0.5739 | 0.258 | air | asphere |
| 5 | infinity | 0.038 | air |  |
| 6 | 8.7119 | 0.282 | 1.5442 / 55.9143 | element 3, asphere |
| 7 | -4.3087 | 0.151 | air | asphere |
| 8 | -3.6889 | 0.168 | 1.5346 / 56.171 | element 4, asphere |
| 9 | -1.1399 | 0.15 | air | asphere |
| 10 | infinity | 0.4 | 1.52 / 64.2 | cover glass |
| 11 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 2 | 0 | -9.32E-02 | 5.2726E+00 | -2.55745E+01 |
| 3 | 0 | 3.17E-02 | 6.0828E+00 | -1.86559E+01 |
| 4 | 0 | -1.924E-01 | 3.7326E+00 | -1.40578E+01 |
| 6 | 0 | 5.037E-01 | -1.2492E+00 | 2.2345E+00 |
| 7 | 0 | -6.927E-01 | -9.679E-01 | -3.051E+00 |
| 8 | 0 | 2.22E-01 | -4.6141E+00 | -1.11577E+01 |
| 9 | 0 | 6.515E-01 | -4.6962E+00 | 7.89E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9655 | mm | 0.00386 | printed | lens table of Tables 1 and 2 in text.md |
| im | paraxial image distance from the last surface |  | 0.05 | mm | 0.03 | printed | last thickness of Table 1; the place is chosen for the whole picture |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces are numbered 1 to 11 here; the patent calls them 121, 122, 131, 132, 140 (stop), 151,
  152, 161, 162, 271 and 272.
- The object of the patent is curved with a radius of 300 mm. The file has the distance on the axis
  only.
- Many faces have an A2 term, which adds to the curvature.
- The table was read by an AI from the text of the patent and traced before it was taken.
