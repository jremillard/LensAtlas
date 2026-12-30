# Achromatic lens with a diffractive surface, 3 elements, 99.9 mm, f/6.7

- lens: US6266191B1/embodiment-9
- source: US6266191B1
- example: Embodiment 9, in text.md
- type: achromatic lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.9
- f_number: 6.7
- wavelength_um: 0.5876
- reading: AI

## Description

A small telescope objective by Asahi Kogaku (Pentax) in which a diffractive surface corrects the
rest of the color error of a glass achromat (the secondary spectrum). The grating is on surface 5. 3
elements, 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.392 | 2 | 1.61272 / 58.7 | element 1 |
| 2 | -62.334 | 0.1 | air |  |
| 3 | -59.861 | 1.5 | 1.72825 / 28.5 | element 2 |
| 4 | -273.305 | 70.04 | air |  |
| 5 | 5.165 | 3 | 1.58547 / 29.9 | element 3, asphere, diffractive |
| 6 | 3.639 | 19.9828 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -1.36E-05 | -1.24E-06 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -8.52373E-04 | 6.05069E-07 | -3.20114E-07 | -5.86267E-09 | -1.4659E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.9 | mm | 0.3996 | printed | lens table of embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the diffractive terms P2, P4 ... in waves of 588 nm. Here they are multiplied
  with the wavelength. The printed focal length of the grating (586.6 mm) and the printed path
  difference at the edge (-6.31 waves at a height of 2.08 mm) follow from them.
- US6366405B2 is a later patent with the same text and the same nine embodiments. It is not filed
  again.
- The table was read by an AI from the text of the patent and traced before it was taken.
