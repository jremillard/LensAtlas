# Mirror relay 1:2 of a laser pattern writer, used off the axis

- lens: US6084706A/relay-1-2
- source: US6084706A
- example: Code V listing "1:2 Relay, Unfolded" in text.md
- type: lithography, mirrors
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: -2
- numerical_aperture: 0.0319
- wavelength_um: 0.351
- reading: AI

## Description

A relay of three mirrors by Etec Systems that copies the row of laser spots in a machine that writes
masks for computer chips, two times larger. Like an Offner relay it works in a ring around the axis;
the first and the last mirror are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 351 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 244.00413 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.06375.
- Field: object heights up to 46.018.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -277.96363 | -139.34646 | mirror | mirror m1 |
| 2 | sphere | -185.1373 | 263.21116 | mirror | mirror m2, stop |
| 3 | even asphere | -537.84983 | -668.41926 | mirror | mirror m3 |
| 4 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | 0.129314 | -1.186281684098E-14 |
| 3 | -0.209402 | -5.096384991819E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | -2 |  | 0.008 | printed | "RED 2.0000" in the listing |
| bf | paraxial image from the last surface |  | -668.41926 | mm | 0.05 | printed | "IMG DIS -26.3157" in the listing |
| f | focal length |  | 6957.94 | mm | 30 | printed | "EFL -273.9346" (inches) in the listing; the sign is that of the space behind the mirrors |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The listing is in inches. All lengths here are multiplied by 25.4.
- The listing shifts the axis of the mirrors by 0.849944 inch to the side of the row of spots. Here
  the object is shifted instead: it lies 21.589 mm beside the axis and reaches 40.64 mm to both
  sides along the row, so its height is 21.6 to 46.0 mm. Rays on the axis say little.
- Traced with three-dimensional rays, all light of a point in the row lands within 8 to 14 µm around
  its center.
- The machine works with light of 350 to 387 nm. Mirrors do not care about the color.
- The same listing has a 1:1 relay and a 2.5:1 relay with tilted mirrors. They are not in LensAtlas
  yet.
- The table was read by an AI from the text of the patent and traced before it was taken.
