# Laser scanning lens with a slanted compensation lens, 200 mm

- lens: US6853470B2/example-1
- source: US6853470B2
- example: First example, Tables 1 to 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid, even asphere, freeform XY polynomial, tilted and decentered
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 31
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for laser printers, by Pentax: a lens near the turning mirror and a long thin lens
near the drum. The thin lens sits off the axis and is shaped so that light reflected from it does
not come back to the mirror and make ghost lines. Its free-form front straightens the scan line
again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- y runs along the scan line, x across it. The patent calls them Y and Z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Toroid (surface 2): along the scan line z = c y² / (1 + sqrt(1 - (1+K) c² y²)) + sum of A_n y^n,
  with c = 1/(radius y). At each y the curve across it is a circle in the plane of the normal, with
  the radius r(y): 1/r(y) = 1/(radius x) + sum of D_n y^n.
- XY polynomial (surface 4): z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times
  x^n y^m, with c = 1/radius and r² = x² + y². The patent calls the coefficients B_mn.
- The refractive index is that at 780 nm.

## System

- Object at infinity.
- Stop: 42 in front of surface 1.
- Entrance pupil diameter: not given. Use 5. No expected value depends on it.
- Half field: 31 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -185.6 | 10 | 1.48617 | scanning lens |
| 2 | toroid | y: -63, x: -100 | 112.5 | air | asphere, radius in x changes along y |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | -577.54 | 5 | 1.48617 | compensation lens |
| 5 | sphere | -1800 | 82.76 | air |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity |  |  | image, the drum of the printer |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.19E-7 | -1.92E-12 | 1.38E-15 | -3.29E-18 |

Change of the radius of surface 2 across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 |
|---|---|---|---|---|---|---|
| 2 | 1.11E-05 | 2.23E-06 | 1.89E-08 | -8.32E-09 | -1.51E-11 | 2.49E-12 |

| term | surface 4 |
|---|---|
| K | 0 |
| x^0 y^2 | 5.09E-05 |
| x^0 y^4 | 1.16E-07 |
| x^0 y^6 | -5.26E-12 |
| x^0 y^8 | 1.40E-16 |
| x^1 y^0 | 3.28E-02 |
| x^1 y^2 | -4.27E-07 |
| x^1 y^4 | -1.24E-10 |
| x^1 y^6 | 1.48E-14 |
| x^1 y^8 | -6.67E-19 |
| x^2 y^0 | 1.86E-02 |
| x^2 y^2 | -4.33E-07 |
| x^2 y^4 | -7.82E-12 |
| x^2 y^6 | 1.69E-15 |
| x^3 y^0 | 7.06E-06 |
| x^3 y^2 | -6.71E-10 |
| x^3 y^4 | -4.54E-13 |
| x^3 y^6 | -3.08E-19 |
| x^4 y^0 | -7.10E-07 |
| x^4 y^2 | -8.62E-11 |
| x^4 y^4 | -1.43E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 2.5 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -0.1 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | text.md: focal length of the first example |
| height | height y of the chief ray in the image plane | field 31 degrees in y | 108.2 | mm | 0.5 | printed | text.md: focal length times the angle; the whole scan line is 216 mm |
| center | place x of the ray through the middle of the stop in the image plane | field 0 | 0 | mm | 0.05 | printed | Table 1, text.md: place of the image, DECZ of surface 8 |
| straightness | largest difference of the places x in the image plane | fields 0, 10, 20 and 31 degrees in y | 0 | mm | 0.02 | printed | text.md: the free-form surface compensates the bow |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon). The light goes straight on here, without the fold. The
  scan turns the direction of the light.
- The cylinder lens in front of the mirror (-51.08 mm, index 1.51072 at 780 nm, 97 mm before the
  mirror) is left out; in the direction x the light really comes from a line on the mirror and is
  sharp on the drum, while along y it is parallel.
- The table gives the shift of each surface against the one before (DECZ). So the image is 2.5 - 0.1
  = 2.4 mm off the axis of the first lens.
- Ray trace: focal length 199.72 mm, places on the drum at 0, 10, 20 and 31 degrees: 0.00, 34.93,
  69.84, 108.26 mm along the scan line and -0.015, -0.016, -0.017, -0.008 mm across it.
- The second example is left out. As printed its scan line is neither straight nor sharp: the
  coefficient B02 seems to be a misprint (3.83E-3, about 9.83E-3 is needed), and the tilt of its
  rear surface is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
