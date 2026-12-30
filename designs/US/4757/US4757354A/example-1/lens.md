# Mirror and lens projection system for 193 nm, reduction 5 times, F/1.3

- lens: US4757354A/example-1
- source: US4757354A
- example: the only table (FIG. 6 and 7)
- type: lithography, mirrors and lenses
- elements: 7
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.193
- reading: AI

## Description

An early projection system for making chips with the light of an excimer laser. Four lenses and a
thin aspheric plate make the light of the mask nearly parallel. A large hollow mirror with a hole
and a small round mirror in front of it then form the picture, five times smaller, behind the hole.
Both mirrors have their common center in the plate, where the stop lies. By Matsushita.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193 nm (fused silica).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 496.84 from surface 1.
- Stop: surface 10.
- Aperture: numerical aperture 0.32. It is printed for the side of the image.
- Field: not given in the text.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 232.659 | 13.027 | 1.560769 |  |
| 2 | sphere | -1307.074 | 17.669 | air |  |
| 3 | sphere | -217.552 | 7.682 | 1.560769 |  |
| 4 | sphere | 222.203 | 48.397 | air |  |
| 5 | sphere | infinity | 9.768 | 1.560769 |  |
| 6 | sphere | -209.132 | 0.163 | air |  |
| 7 | even asphere | 732.966 | 5.024 | 1.560769 |  |
| 8 | sphere | infinity | 0.8 | air |  |
| 9 | sphere | infinity | 5.028 | 1.560769 |  |
| 10 | even asphere | infinity | 90.426 | air |  |
| 11 | even asphere | -90.426 | -24.556 | mirror |  |
| 12 | sphere | -65.869 | 55.411 | mirror |  |
| 13 | sphere | infinity |  |  | image |

Materials are the index at 193 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.45E-08 | 3.2E-13 | 0 | 0 |
| 10 | 0 | 2.4233E-07 | 2.2897E-11 | 1.6851E-15 | -1.3901E-19 |
| 11 | 0 | 1.9573E-09 | 1.1446E-12 | 2.3025E-16 | -6.002E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text (37) |
| magnification | magnification |  | -0.2 |  | 0.001 | printed | text (37) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of the mask and the picture are not printed. They are calculated from the printed
  magnification of 1/5.
- The patent prints the F-number 1.3 for the focal length of 100 mm, so the entrance pupil is about
  77 mm wide. For the picture five times smaller this gives the numerical aperture 0.32.
- The table prints radius 0 for flat faces.
- The hollow mirror has a hole for the light on its way to the picture. The small mirror covers the
  middle of the beam. Neither diameter is printed.
- The stop is taken at surface 10, the face of the plate where the common center of both mirrors
  lies (text (33): the center of the entrance pupil).
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.32 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.2), and the patent gives the
  numerical aperture where the picture is.
