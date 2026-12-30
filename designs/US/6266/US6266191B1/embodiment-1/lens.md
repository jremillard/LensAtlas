# Achromatic lens with a diffractive surface, 2 elements, 100 mm, f/6.7

- lens: US6266191B1/embodiment-1
- source: US6266191B1
- example: Embodiment 1, in text.md
- type: achromatic lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 6.7
- wavelength_um: 0.5876
- reading: AI

## Description

A small telescope objective by Asahi Kogaku (Pentax) in which a diffractive surface corrects the
rest of the color error of a glass achromat (the secondary spectrum). The grating is on the front
face. 2 elements, 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.517 | 2 | 1.49176 / 57.4 | element 1, asphere, diffractive |
| 2 | -48.965 | 0.1 | air |  |
| 3 | -61.642 | 1.5 | 1.67270 / 32.1 | element 2 |
| 4 | -1723.64 | 97.5303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.45E-06 | -1.6625E-09 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -5.29568E-05 | 4.49824E-08 | -1.93971E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the diffractive terms P2, P4 ... in waves of 588 nm. Here they are multiplied
  with the wavelength. The printed focal length of the grating (9941.64 mm) and the printed path
  difference at the edge (-4.83 waves at a height of 7.5 mm) follow from them.
- The patent prints -61.462 for the radius of surface 3. It is -61.642: with it the focal length is
  100.00 as printed (instead of 100.31), and the lens is sharp to 0.0001 mm.
- US6366405B2 is a later patent with the same text and the same nine embodiments. It is not filed
  again.
- The table was read by an AI from the text of the patent and traced before it was taken.
