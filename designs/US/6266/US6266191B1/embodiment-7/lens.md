# Achromatic lens with a diffractive surface, 3 elements, 99.91 mm, f/6.7

- lens: US6266191B1/embodiment-7
- source: US6266191B1
- example: Embodiment 7, in text.md
- type: achromatic lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.91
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ
  in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.933 | 2 | 1.51633 / 64.1 | element 1 |
| 2 | -36.542 | 0.1 | air |  |
| 3 | -36.744 | 1.5 | 1.62004 / 36.3 | element 2 |
| 4 | -148.848 | 10 | air |  |
| 5 | 18.582 | 4 | 1.58547 / 29.9 | element 3, asphere, diffractive |
| 6 | 16.446 | 78.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 2.163E-07 | -3.469E-10 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 5 | -1.01248E-04 | 1.43852E-07 | -4.1383E-10 | -5.14708E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.91 | mm | 0.3996 | printed | lens table of embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the diffractive terms P2, P4 ... in waves of 588 nm. Here they are multiplied
  with the wavelength. The printed focal length of the grating (4938.56 mm) and the printed path
  difference at the edge (-6.97 waves at a height of 6.53 mm) follow from them.
- US6366405B2 is a later patent with the same text and the same nine embodiments. It is not filed
  again.
- The table was read by an AI from the text of the patent and traced before it was taken.
