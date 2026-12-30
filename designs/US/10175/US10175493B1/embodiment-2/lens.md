# Infrared dot projector lens f/2.56, 3.12 mm, embodiment 2

- lens: US10175493B1/embodiment-2
- source: US10175493B1
- example: Tables 2A to 2D in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.12
- f_number: 2.56
- half_field_deg: 10.9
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

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.26 | 1.451 / 67.8 | diffraction grating plate, element 1 |
| 3 | infinity | 0.05 | air |  |
| 4 | infinity | 0.352 | 1.508 / 64.2 | focus tunable layer, polymer, element 2 |
| 5 | infinity | 0.08 | air |  |
| 6 | 1.089 | 0.443 | 1.641 / 19.5 | element 1, element 3, asphere |
| 7 | 1.798 | 0.05 | air | asphere |
| 8 | 0.861 | 0.629 | 1.536 / 56.1 | element 2, element 4, asphere |
| 9 | 0.816 | 0.445 | air | asphere |
| 10 | -0.639 | 0.3 | 1.618 / 22.5 | element 3, element 5, asphere |
| 11 | -0.838 | 0.153 | air | asphere |
| 12 | -1.119 | 0.76 | 1.618 / 22.5 | element 4, element 6, asphere |
| 13 | -0.871 | 0.201 | air | to the image, asphere |

Materials are index at 940 nm / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0.10563 | 1.525E-02 | 8.6299E-03 | 3.9978E-02 | 9.6474E-02 | 8.2394E-02 |
| 7 | 1.0342 | 1.0738E-02 | 6.1301E-02 | 2.267E-01 | 5.2872E-01 | 1.1756E-01 |
| 8 | -0.13046 | -3.5822E-02 | -1.906E-03 | 1.0143E-01 | 2.5714E-01 | 0 |
| 9 | -0.74496 | 3.017E-01 | -3.8235E-01 | 1.7018E+00 | -3.2807E+01 | 0 |
| 10 | 0.25859 | 3.047E-01 | 4.96E+00 | -2.6959E+01 | -9.4032E+01 | 0 |
| 11 | -0.75435 | 1.6966E+00 | 3.8749E+00 | 1.2713E+01 | -7.1634E+01 | 0 |
| 12 | -2.0595 | 1.043E+00 | -5.9033E-01 | 9.4912E+00 | -3.3674E+01 | 3.1745E+01 |
| 13 | 0.048649 | 6.5163E-02 | -4.9635E-02 | 5.5285E-01 | -7.7856E-01 | 1.3971E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 3.12 | mm | 0.012 | printed | Tables 2A to 2D in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.201 | mm | 0.01 | printed | Tables 2A to 2D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mode 1 (20 degrees Celsius): surface 4 is plane. In mode 2 (50 degrees) its radius is 210 mm and
  makes good the change of the plastic lenses with temperature.
- The plate behind the stop carries a grating that multiplies the dots. It is entered as a plane
  plate.
- In table 2B some rows have fewer numbers than columns: A12 belongs to surfaces 6, 7; A12 belongs
  to surfaces 12, 13. Every other choice makes the picture at least three times less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
