# DVD objective, 1 glass element with an aspheric lacquer layer, NA 0.6

- lens: US6707607B2/embodiment
- source: US6707607B2
- example: Embodiment, in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.6
- wavelength_um: 0.66
- reading: AI

## Description

A single lens that reads and writes DVDs, by Philips. The body is a glass lens with a sphere and a
flat face; a layer of lacquer 17 micrometers thick on the sphere has the aspheric shape. The patent
adds rings a few micrometers high to the surface. They are whole wavelengths thick, so they do
nothing for a straight beam, but when the disc or the lens is tilted they cancel part of the coma.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 660 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.3.
- Half field: 1 degrees.
- Image plane: the information layer behind the cover layer.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.065995 | 0.017 | 1.5640 | lacquer layer, asphere |
| 2 | 2.28 | 1.817 | 1.7682 | lens body, LAFN28 |
| 3 | infinity | 1.353 | air |  |
| 4 | infinity | 0.6 | 1.5796 | cover layer of the disc |
| 5 | infinity | 0 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 4.5950331E-03 | -1.6786429E-04 | -4.2268162E-05 | -8.5889657E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na | numerical aperture at the image | full aperture | 0.6 |  | 0.006 | printed | text.md, embodiment |
| wd | distance from surface 3 to surface 4 with the focus on surface 5 |  | 1.353 | mm | 0.01 | printed | text.md, free working distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the asphere as a sum of even powers, z = B2 r² + B4 r⁴ + ... The first term is
  written here as the radius 1 / (2 B2) with K = -1.
- Two signs are corrected: B4 is printed -0.0045950331 and B10 +8.5889657 10^-6. As printed, the rim
  rays cross the axis 0.32 mm behind the focus and the numerical aperture is 0.53. With B4 positive
  and B10 negative all rays come together within 0.002 mm and the aperture is the printed 0.6. No
  other choice of signs comes close.
- The rings (table 1 in the text, heights 10.8, -8.8 and -20.1 micrometers between fixed parts of
  the pupil) are left out: they do not change the straight beam.
- The field is the largest field angle the patent uses, 0.0175 radians.
- The table was read by an AI from the text of the patent and traced before it was taken.
