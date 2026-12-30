# Objective for DVD and CD with two ring zones, DVD, outer zone

- lens: US6624941B2/dvd-outer
- source: US6624941B2
- example: Table 1 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.654
- reading: AI

## Description

A plastic objective lens by Pentax that reads DVDs with red light through 0.6 mm of plastic and CDs
with infrared light through 1.2 mm. Fine rings on the front surface balance the thicker cover of the
CD.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 654 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.654 um, first order. At another wavelength λ the path is φ λ / 0.654 (λ in um). A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 4.046.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.148 | 2.2 | 1.54067 | element 1, asphere, diffractive |
| 2 | -8.185 | 1.754 | air | working distance, printed, asphere |
| 3 | infinity | 0.6 | 1.57995 | disc cover layer |
| 4 | infinity | 0 | air | to the image |

Materials are refractive indices at 654 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -9.839E-04 | 8.702E-05 | -2.022E-04 | 6.6044E-05 | -1.1664E-05 |
| 2 | 0 | 1.428E-02 | -2.043E-03 | -9.308E-05 | -1.647E-05 | 6.745E-06 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -1.985E-03 | -4.85922E-04 | -9.2214E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focal distance | at 654 nm, behind the disc cover layer, for the printed working distance 1.754 | 0 | mm | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front surface has two zones with different shape: inside 1.538 mm from the axis the common
  zone, outside it, up to 2.023 mm, the zone for DVD only. Each zone is a file of its own.
- The focal length is not printed; 3.360 mm is calculated.
- The patent does not print the index of the disc cover layer. Polycarbonate is used, 1.5799. With
  it the light comes together at the end of the cover layer, at the printed working distance.
- Outer zone, A8: the patent prints -2.022e-5. With -2.022e-4 all rays of the zone meet within 3 µm
  at the printed working distance, with the printed value they miss by up to 0.34 mm. No other
  single change does that.
- The table prints "refractive index at 645 nm"; the text and the rest of the table say 654 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
