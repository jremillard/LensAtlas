# Infrared dot projector lens f/2.22, 3.24 mm, embodiment 4

- lens: US10175493B1/embodiment-4
- source: US10175493B1
- example: Tables 4A to 4D in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.24
- f_number: 2.22
- half_field_deg: 10.5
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

- Object at a distance of 720 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.018 | air | stop |
| 2 | infinity | 0.312 | 1.451 / 67.8 | diffraction grating plate, element 1 |
| 3 | infinity | 0.018 | air |  |
| 4 | infinity | 0.396 | 1.508 / 64.2 | focus tunable layer, polymer, element 2 |
| 5 | infinity | 0.096 | air |  |
| 6 | 1.38 | 0.607 | 1.669 / 31.1 | element 1, element 3 |
| 7 | 3.314 | 0.06 | air |  |
| 8 | 0.931 | 0.524 | 1.618 / 22.5 | element 2, element 4, asphere |
| 9 | 0.688 | 0.688 | air | asphere |
| 10 | -0.848 | 0.36 | 1.618 / 22.5 | element 3, element 5, asphere |
| 11 | -0.726 | 0.161 | air | asphere |
| 12 | -0.899 | 0.6 | 1.618 / 22.5 | element 4, element 6, asphere |
| 13 | -0.917 | 0.241 | air | to the image, asphere |

Materials are index at 940 nm / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.066711 | 5.4775E-03 | 7.0765E-04 | -3.2892E-02 | -2.9521E-02 |
| 9 | -0.17888 | 1.9525E-01 | 3.6445E-01 | -1.747E-02 | 0 |
| 10 | 1.2865 | -1.3965E-01 | 5.3128E+00 | -1.3691E+01 | 0 |
| 11 | -0.70351 | 9.558E-01 | 2.9201E+00 | 3.3662E+00 | -2.05E+01 |
| 12 | -4.8663 | 6.1009E-01 | 1.7571E+00 | -3.6877E+00 | 1.8328E+00 |
| 13 | -0.25812 | 1.5708E-01 | -6.7566E-02 | -7.1546E-03 | 8.9221E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 3.24 | mm | 0.013 | printed | Tables 4A to 4D in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.241 | mm | 0.01 | printed | Tables 4A to 4D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mode 1 (20 degrees Celsius): surface 5 is plane. In mode 2 (50 degrees) its radius is 1800 mm and
  makes good the change of the plastic lenses with temperature.
- The plate behind the stop carries a grating that multiplies the dots. It is entered as a plane
  plate.
- In table 4B some rows have fewer numbers than columns: A10 belongs to surface 8. Every other
  choice makes the picture at least three times less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
