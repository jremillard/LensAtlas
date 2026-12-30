# Optical disc lens, two lenses with one asphere, NA 0.47, laser at a finite distance

- lens: US4767202A/embodiment-33
- source: US4767202A
- example: Embodiment 33, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.15
- numerical_aperture: 0.47
- wavelength_um: 0.8
- reading: AI

## Description

A lens that images a laser diode directly onto an optical disc, without a collimator, by Minolta. It
has two glass lenses, and one surface (surface 4) is aspheric. The light passes a glass block, for
example a beam splitter, before the lens. All lengths are for a focal length of 1. From the patent
"Objective lens system for optical recording type disks".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm, the wavelength of the laser. Abbe numbers are not printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Surfaces 1 and 2 are the glass block (rg1, rg2 of the patent), the last two are the cover of the
  disc (rp1, rp2).

## System

- Object at a distance of 5.201 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Numerical aperture at the object 0.0705.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.51078 | glass block (beam splitter) |
| 2 | infinity | 1 | air |  |
| 3 | 1.294 | 0.602 | 1.76492 |  |
| 4 | 15.142 | 0.351 | air | asphere |
| 5 | 1.769 | 0.403 | 1.76492 |  |
| 6 | -1.709 | 0.416 | air |  |
| 7 | infinity | 0.24 | 1.57147 | cover of the disc |

Materials are the index only.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.96438 | 2.5992E-01 | 9.902E-02 | 4.7836E-02 | 1.0387E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.15 |  | 0.004 | printed | head of the table |
| cover_image | distance of the picture behind the front of the disc cover |  | 0.24 | mm | 0.006 | printed | table: thickness of the disc |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 mm (lenses without the glass block).
- The object distance is not printed. It is calculated here from the printed magnification.
- The patent gives the conic as the quadric surface coefficient epsilon = 0.03562. K = epsilon - 1.
- The patent prints C1 = 0.1. That would change the focal length and spoil the picture. All other
  embodiments have 0 or leave it out, and with 0 the printed focal length and the picture come out
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
