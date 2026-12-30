# Acrylic lens with a stepped front and an aspheric rear, keeps its focus when warm, f 204 mm

- lens: US6262844B1/hybrid-2
- source: US6262844B1
- example: Table 2, Athermal Hybrid #2, in text.md
- type: athermal lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 204.2
- f_number: 10.25
- wavelength_um: 0.6328
- reading: AI

## Description

A single acrylic lens that keeps its focus from 20 to 70 degrees. Its front is a staircase of flat
rings, all parallel, that follow a hollow sphere. Each step is one wave deep, so the front bends no
light at 20 degrees, but when the lens expands it takes away as much power as the rear surface
gains. Extra aspheric terms on the rear remove the small spherical aberration that is left.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.6328 um. The patent names only acrylic. 1.4898 is the usual value for
  acrylic at this wavelength. It gives the printed focal length, and it fits the ring radii of Table
  3.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.6328 um, first order. At another wavelength λ the path is φ λ / 0.6328 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 20.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -59.5 | 5.25 | 1.4898 | element 1, stepped surface, diffractive |
| 2 | -100 | 204.2 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 3.5405 | 7.1852E-07 | 2.0033E-10 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -4.11597E-03 | -2.90655E-07 | -4.10501E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 204.2 | mm | 0.2 | printed | Table 2 in text.md |
| bf | back focal distance |  | 204.2 | mm | 0.2 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The steps are written as a diffractive surface on the base sphere of -59.5 mm. The coefficients
  are calculated: they cancel the refraction of the sphere, because every ring is flat. The
  wavelength of 632.8 nm is not printed. It follows from the ring radii of Table 3 (0.39211, 0.55452
  mm ...): they need steps of 1.292 um, which is one wave of red helium-neon light in acrylic,
  0.6328 / (1.4898 - 1).
- This holds at 632.8 nm and 20 degrees. The change with temperature is printed but cannot be
  written in this file.
- Traced, light at the edge focuses 0.08 mm behind the middle, which is inside the depth of focus of
  about 0.13 mm at F/10. The patent says "essentially diffraction limited".
- The table was read by an AI from the text of the patent and traced before it was taken.
