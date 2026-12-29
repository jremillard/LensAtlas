# Projection system with a concave mirror for printing circuits, same size as the mask

- lens: US5559629A/illustration-3
- source: US5559629A
- example: Specific Illustration Number 3, in text.md
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, conic, mirror
- materials: LLF6, PBM8, SiO2
- configurations: 1
- object: finite
- numerical_aperture: 0.14
- magnification: 1.0
- wavelength_um: 0.405
- reading: AI

## Description

A projection system that copies a mask onto a circuit board or panel at the same size, by Tamarack
Scientific, from the patent "Unit magnification projection system and method". It is a Dyson system:
the light goes through prisms and lenses to one concave mirror and back through the same lenses.
Because the lenses are passed twice, there is hardly any distortion. It works with the blue and near
ultraviolet light of a mercury lamp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 405 nm, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints inches. All lengths are converted to mm here.

## System

- Object at a distance of 30.48 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.14.
- Field: image heights up to 42.4.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6.35 | SiO2 | patent surface 1 |
| 2 | sphere | infinity | 0.381 | air | patent surface 2 |
| 3 | sphere | infinity | 157.48 | SiO2 | patent surface 3 |
| 4 | sphere | infinity | 0.381 | air | patent surface 4 |
| 5 | sphere | -16144.1003 | 55.88 | SiO2 | patent surface 5 |
| 6 | sphere | -184.2897 | 0.03048 | air | patent surface 6 |
| 7 | sphere | -184.33034 | 29.8196 | LLF6 | patent surface 7 |
| 8 | sphere | -415.44748 | 252.08484 | air | patent surface 8 |
| 9 | sphere | -1193.41138 | 38.1 | PBM8 | patent surface 9 |
| 10 | sphere | -979.95486 | 826.01562 | air | patent surface 10 |
| 11 | conic | -1398.09474 | -826.01562 | mirror | concave mirror, stop, patent surface 12 |
| 12 | sphere | -979.95486 | -38.1 | PBM8 | patent surface 13 |
| 13 | sphere | -1193.41138 | -252.08484 | air | patent surface 14 |
| 14 | sphere | -415.44748 | -29.8196 | LLF6 | patent surface 15 |
| 15 | sphere | -184.33034 | -0.03048 | air | patent surface 16 |
| 16 | sphere | -184.2897 | -55.88 | SiO2 | patent surface 17 |
| 17 | sphere | -16144.1003 | -0.381 | air | patent surface 18 |
| 18 | sphere | infinity | -157.48 | SiO2 | patent surface 19 |
| 19 | sphere | infinity | -0.381 | air | patent surface 20 |
| 20 | sphere | infinity | -6.35 | SiO2 | patent surface 21 |
| 21 | sphere | infinity | -30.48 | air | patent surface 22 |
| 22 | sphere | infinity |  |  | image |

Index at 405 nm: SiO2 1.46958, LLF6 1.55042, PBM8 1.62244. A mirror sends the light back.

| surface | K |
|---|---|
| 11 | -0.06824965 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 1 |  | 0.002 | printed | title |
| bf | paraxial image from the last surface of the table |  | -30.48 | mm | 0.05 | printed | last space of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses and prints no index at 405 nm. The indices follow from dispersion
  formulas: SiO2 from Malitson, the others from the data of Schott (F2, FK3), Hikari (LLF6) and
  Ohara (PBM8) in the database refractiveindex.info.
- With these numbers the image lies 0.032 mm from the printed place, on a light path of about 4 m.
- Aperture: the text says that the stop can be changed for numerical apertures between, for example,
  0.14 and 0.07. The larger one is used.
- Field: the patent speaks of a square of 60 mm x 60 mm. Half of its diagonal is 42.4 mm.
- The table prints the thick prisms as plates, with the light drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
