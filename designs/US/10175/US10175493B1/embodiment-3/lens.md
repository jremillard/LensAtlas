# Infrared dot projector lens f/2.67, 3.18 mm, embodiment 3

- lens: US10175493B1/embodiment-3
- source: US10175493B1
- example: Tables 3A to 3D in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.18
- f_number: 2.67
- half_field_deg: 9.8
- wavelength_um: 0.94
- reading: AI

## Description

Lens that projects a dot pattern at 940 nm from a laser chip, with a grating plate and a polymer
layer of adjustable curvature in front of 4 lens elements. By Largan Precision Co., Ltd., from the
patent "Projection lens system, projection apparatus, sensing module and electronic device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm, as printed. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.15 | 1.451 / 67.8 | diffraction grating plate, element 1 |
| 3 | infinity | 0.015 | air |  |
| 4 | infinity | 0.15 | 1.508 / 64.2 | cover glass, element 2 |
| 5 | infinity | 0.05 | air |  |
| 6 | infinity | 0.4 | 1.525 / 55.9 | focus tunable layer, polymer, element 3 |
| 7 | infinity | 0.05 | air |  |
| 8 | 1.179 | 0.58 | 1.669 / 31.1 | element 1, element 4 |
| 9 | 2.78 | 0.108 | air |  |
| 10 | 0.974 | 0.551 | 1.618 / 22.5 | element 2, element 5, asphere |
| 11 | 0.621 | 0.591 | air | asphere |
| 12 | -0.681 | 0.241 | 1.641 / 19.5 | element 3, element 6, asphere |
| 13 | -0.743 | 0.161 | air | asphere |
| 14 | -1.179 | 0.58 | 1.535 / 56 | element 4, element 7, asphere |
| 15 | -0.8 | 0.19 | air | to the image, asphere |

Materials are index at 940 nm / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -0.71997 | 4.7212E-02 | -3.4382E-02 | -1.1875E-02 | -2.1859E-01 | 0 |
| 11 | -1.2333 | 7.4741E-01 | 4.8696E-01 | 2.6394E+00 | -1.0899E+01 | 0 |
| 12 | -1.51 | -5.7898E-01 | 4.2559E+00 | 1.039E+01 | -1.7934E+02 | 0 |
| 13 | -0.82492 | 9.7433E-01 | 4.4853E+00 | 1.4216E+01 | -7.7275E+01 | 0 |
| 14 | 1.8381 | 1.1363E+00 | 2.2262E+00 | -4.0842E+00 | 2.828E+00 | 0 |
| 15 | -0.37006 | -2.5393E-02 | -1.2615E-02 | 1.0175E+00 | -4.0036E+00 | 8.866E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 3.18 | mm | 0.013 | printed | Tables 3A to 3D in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.19 | mm | 0.01 | printed | Tables 3A to 3D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mode 1 (20 degrees Celsius): surface 7 is plane. In mode 2 (50 degrees) its radius is 900 mm and
  makes good the change of the plastic lenses with temperature.
- The plate behind the stop carries a grating that multiplies the dots. It is entered as a plane
  plate.
- In table 3B some rows have fewer numbers than columns: A12 belongs to surface 15. Every other
  choice makes the picture at least three times less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
