# Infrared dot projector lens f/2.27, 3.37 mm, embodiment 5

- lens: US10175493B1/embodiment-5
- source: US10175493B1
- example: Tables 5A to 5D in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.37
- f_number: 2.27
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

- Object at a distance of 750 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.019 | air | stop |
| 2 | infinity | 0.325 | 1.451 / 67.8 | diffraction grating plate, element 1 |
| 3 | infinity | 0.019 | air |  |
| 4 | infinity | 0.413 | 1.508 / 64.2 | focus tunable layer, polymer, element 2 |
| 5 | infinity | 0.1 | air |  |
| 6 | 1.875 | 0.75 | 1.966 / 25.5 | element 1, element 3 |
| 7 | 4.849 | 0.063 | air |  |
| 8 | 0.836 | 0.405 | 1.634 / 20.4 | element 2, element 4, asphere |
| 9 | 0.566 | 0.738 | air | asphere |
| 10 | -1.932 | 0.263 | 1.634 / 20.4 | element 3, element 5, asphere |
| 11 | -2.288 | 0.283 | air | asphere |
| 12 | -1.659 | 0.625 | 1.535 / 56 | element 4, element 6, asphere |
| 13 | -0.876 | 0.25 | air | to the image, asphere |

Materials are index at 940 nm / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.80657 | 9.7927E-02 | 1.1778E-01 | -2.2499E-01 | 1.5963E-01 | 0 |
| 9 | -1.0344 | 4.6246E-01 | 4.7638E-01 | -7.8147E-01 | -2.6611E+00 | 0 |
| 10 | 2.3492 | 2.3136E-01 | -9.2273E-01 | 5.96E+00 | -3.6641E+01 | 0 |
| 11 | 6.0667 | 9.2604E-01 | -4.0008E-01 | 1.3094E+01 | -4.5088E+01 | 3.579E+01 |
| 12 | 0.87916 | 4.8035E-01 | -3.7909E-01 | 5.5325E+00 | -1.1663E+01 | 7.3283E+00 |
| 13 | 0.00055992 | 5.3849E-02 | 6.2744E-02 | 1.1271E-01 | 1.5834E-02 | 1.2636E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 3.37 | mm | 0.013 | printed | Tables 5A to 5D in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.25 | mm | 0.01 | printed | Tables 5A to 5D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mode 1 (20 degrees Celsius): surface 5 is plane. In mode 2 (50 degrees) its radius is 900 mm and
  makes good the change of the plastic lenses with temperature.
- The plate behind the stop carries a grating that multiplies the dots. It is entered as a plane
  plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
