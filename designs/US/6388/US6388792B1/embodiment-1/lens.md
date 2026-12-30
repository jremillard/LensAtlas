# Laser scanning lens, 2 elements, toroids with changing curvature

- lens: US6388792B1/embodiment-1
- source: US6388792B1
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a high-resolution laser printer with four beams, by Ricoh, made of two lenses
that stand far apart. It writes a spot of about 0.03 mm. The curvature across the scan line changes
along it, and the last surface is aspheric in both directions. Toric surfaces give it a different
power across the scan line: there it images the mirror facet onto the drum, so that a tilted facet
does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: Cs(Y) = 1/Rs + D1 Y + D2 Y² + … + D14 Y¹⁴ (B1
  to B14 in the patent), with Y along the scan line. The radius cell has Rs, the value on the axis.
  The radius is measured in the plane parallel to the axis.
- Surface 4 across the scan line: x = Cs Z² / (1 + sqrt(1 - (1+Ks) Cs² Z²)) + sum of the terms x^m
  y^n, with Ks = C0 + C1 Y + C2 Y² + … and Z (the x of the terms) across the scan line. The terms
  x^4 y^n are I_n of the patent, the terms x^6 y^n are K_n, as in the sister patent US6448998B1.

## System

- Object at infinity.
- Stop: 55.84 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -309.83, x: -42.49 | 30.94 | 1.52398 | asphere |
| 2 | toroid | y: -81.44, x: -3654.71 | 69.52 | air | asphere |
| 3 | toroid | y: -129.99, x: 119.29 | 10.71 | 1.52398 | asphere |
| 4 | toroid | y: -151.53, x: -50.75 | 149.2 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.151 | -9.907E-09 | 3.315E-12 | -2.119E-17 | 1.332E-20 | 0 | 0 |
| 2 | -0.6992 | -4.763E-08 | -3.446E-12 | 1.729E-15 | 2.698E-20 | 0 | 0 |
| 3 | -0.974 | -4.422E-08 | 7.758E-13 | 1.066E-16 | 1.248E-20 | 7.019E-25 | -7.044E-29 |
| 4 | 0.1212 | -6.5E-08 | 1.061E-12 | -1.725E-16 | 1.004E-20 | -1.004E-25 | 3.753E-29 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 | D13 | D14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.752e-05 | 0 | -4.463e-09 | 0 | 7.221e-13 | 0 | -9.163e-18 | 0 | 2.357e-20 | 0 | 0 | 0 | 0 |
| 2 | 1.735e-05 | -1.25e-06 | 1.141e-10 | -2.423e-09 | 6.998e-13 | -2.557e-14 | -4.699e-16 | -1.383e-16 | 1.227e-19 | 2.812e-20 | 0 | 0 | 0 | 0 |
| 3 | 2.764e-06 | 2.283e-06 | 1.729e-11 | -2.528e-10 | -6.03e-14 | -7.846e-15 | 3.024e-17 | -1.882e-19 | -6.466e-21 | 9.925e-23 | 6.647e-25 | -9.07e-27 | -2.589e-29 | 3.261e-31 |
| 4 | 0 | 1.476e-06 | 0 | -2.095e-10 | 0 | -4.77e-15 | 0 | 7.381e-20 | 0 | -4.739e-24 | 0 | -4.706e-27 | 0 | 1.073e-31 |

Conic constant of surface 4 across the scan line (no diffraction here):

| surface | C0 | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | C11 | C12 | C13 | C14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.7256 | -0.00234 | -3.996e-05 | -2.734e-06 | 2.895e-07 | 4.709e-09 | -2.764e-10 | -2.204e-12 | 1.077e-13 | 4.557e-16 | -2.004e-17 | -4.392e-20 | 1.79e-21 | 1.616e-24 | -6.192e-26 |

Higher terms of surface 4 across the scan line:

| term | surface 4 |
|---|---|
| x^4 y^0 | 1.034e-06 |
| x^4 y^1 | 1.586e-09 |
| x^4 y^2 | 4.333e-11 |
| x^4 y^3 | 1.181e-12 |
| x^4 y^4 | -1.16e-13 |
| x^4 y^5 | -2.455e-15 |
| x^4 y^6 | 1.208e-16 |
| x^4 y^7 | 1.113e-18 |
| x^4 y^8 | -4.926e-20 |
| x^4 y^9 | -2.163e-22 |
| x^4 y^10 | 9.416e-24 |
| x^4 y^11 | 1.929e-26 |
| x^4 y^12 | -8.632e-28 |
| x^4 y^13 | -6.515e-31 |
| x^4 y^14 | 3.059e-32 |
| x^6 y^0 | 1.988e-10 |
| x^6 y^1 | -1.518e-10 |
| x^6 y^2 | 8.414e-12 |
| x^6 y^3 | -1.136e-13 |
| x^6 y^4 | 8.051e-15 |
| x^6 y^5 | 2.852e-16 |
| x^6 y^6 | -1.096e-17 |
| x^6 y^7 | -1.576e-19 |
| x^6 y^8 | 4.653e-21 |
| x^6 y^9 | 4.037e-23 |
| x^6 y^10 | -9.619e-25 |
| x^6 y^11 | -5.541e-27 |
| x^6 y^12 | 1.027e-28 |
| x^6 y^13 | 3.782e-31 |
| x^6 y^14 | -5.255e-33 |
| x^6 y^15 | -1.068e-35 |
| x^6 y^16 | 9.556e-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 149.2 | mm | 0.597 | printed | table of embodiment 1 (D5), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent shifts the two lenses along the scan line by 0.225 and 0.227 mm from the ray to the
  middle of the line. The table here has them centered.
- D8 (B8 in the patent) of surface 2: the patent prints -1.383 × 10^-15. With it the focus across
  the scan line is 120 mm off at 38 degrees. With -1.383E-16 it stays on the drum everywhere, so
  that is taken.
- C10 of surface 4: the patent prints -2.004e-1, an exponent that has lost its last digit. With
  -2.004e-17 the conic constant across the scan line stays between -0.8 and -0.2 up to 90 mm from
  the middle; with e-16 or e-18 it runs away to hundreds or thousands.
- Check from -38 to 38 degrees: the focus stays within 0.6 mm of the drum along the scan line and
  within 1.6 mm across it; the magnification from the mirror to the drum stays between 0.674 and
  0.705.
- Embodiment 2 is embodiment 1 of US6448998B1 with rounded numbers. It is left out here.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.704:
  the image lies 149.2 mm behind the lens, the drum 149.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
