# Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.8

- lens: US7072102B2/table-1
- source: US7072102B2
- example: Tables I and II, FIG. 1, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.8
- wavelength_um: 0.15763
- reading: AI

## Description

A five times reducing lens for wafer steppers and scanners, by ASML, based on an older lens by Carl
Zeiss. The first lenses send the light through a beam splitter to a concave mirror and back, and a
last group of lenses focuses it on the wafer. All lenses are of calcium fluoride. The patent turns
the crystals and adds a plate under stress, so that they do not split the light by its polarization.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.5593. The gas between the lenses has
  an index of its own in the table: N2V157 1.00031429.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 38.22 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.16.
- Field: not given in the text.
- Image: surface 54, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 312.337 | 18 | CaF2 |  |
| 2 | sphere | 9682.901 | 83 | N2V157 |  |
| 3 | sphere | infinity | 0 | mirror | flat mirror, drawn straight |
| 4 | sphere | infinity | -414.787 | N2V157 |  |
| 5 | sphere | -405.553 | -22 | CaF2 |  |
| 6 | sphere | -2462.671 | -41.117 | N2V157 |  |
| 7 | sphere | 203.797 | -13 | CaF2 |  |
| 8 | sphere | 1424.672 | -33.321 | N2V157 |  |
| 9 | sphere | 176.135 | -14 | CaF2 |  |
| 10 | sphere | 480.495 | -16.562 | N2V157 |  |
| 11 | sphere | 241.213 | 16.562 | mirror | concave mirror |
| 12 | sphere | 480.495 | 14 | CaF2 |  |
| 13 | sphere | 176.135 | 33.321 | N2V157 |  |
| 14 | sphere | 1424.672 | 13 | CaF2 |  |
| 15 | sphere | 203.797 | 41.117 | N2V157 |  |
| 16 | sphere | -2462.671 | 22 | CaF2 |  |
| 17 | sphere | -405.553 | 409.787 | N2V157 |  |
| 18 | sphere | infinity | 0 | N2V157 |  |
| 19 | sphere | infinity | -70.541 | mirror | flat mirror, drawn straight |
| 20 | sphere | infinity | -59.941 | N2V157 |  |
| 21 | even asphere | -190.019 | -20.601 | CaF2 |  |
| 22 | sphere | -179.904 | -6.323 | N2V157 |  |
| 23 | even asphere | -210.098 | -39.347 | CaF2 |  |
| 24 | sphere | 473.115 | -103.837 | N2V157 |  |
| 25 | even asphere | 3696.826 | -15 | CaF2 |  |
| 26 | sphere | -1457.621 | -116.884 | N2V157 |  |
| 27 | sphere | 245.073 | -15.478 | CaF2 |  |
| 28 | even asphere | 470.016 | -119.416 | N2V157 |  |
| 29 | sphere | -211.145 | -46.407 | CaF2 |  |
| 30 | sphere | 390.083 | -41.6 | N2V157 |  |
| 31 | sphere | 214.849 | -15 | CaF2 |  |
| 32 | even asphere | -152.91 | -22.009 | N2V157 |  |
| 33 | sphere | -456.248 | -36.555 | CaF2 |  |
| 34 | sphere | 231.784 | -1 | N2V157 |  |
| 35 | sphere | 3335.791 | -13.249 | CaF2 |  |
| 36 | sphere | 798.419 | -1 | N2V157 |  |
| 37 | sphere | infinity | -4.033 | N2V157 |  |
| 38 | sphere | -158.376 | -46.695 | CaF2 |  |
| 39 | sphere | -286.107 | -1 | N2V157 |  |
| 40 | sphere | -172.677 | -12 | CaF2 |  |
| 41 | even asphere | -126.53 | -15.768 | N2V157 |  |
| 42 | sphere | -216.243 | -41.405 | CaF2 |  |
| 43 | sphere | 241 | -1 | N2V157 |  |
| 44 | sphere | -92.147 | -44.386 | CaF2 |  |
| 45 | even asphere | -251.015 | -2.21 | N2V157 |  |
| 46 | sphere | -162.887 | -24.949 | CaF2 |  |
| 47 | sphere | infinity | 0 | N2V157 |  |
| 48 | sphere | infinity | -10.701 | CaF2 |  |
| 49 | sphere | infinity | 0 | N2V157 |  |
| 50 | sphere | infinity | -11 | CaF2 |  |
| 51 | even asphere | 556.157 | 0 | N2V157 |  |
| 52 | sphere | infinity | -6 | CaF2 |  |
| 53 | sphere | infinity | -12 | N2V157 |  |
| 54 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.5593. A mirror sends the light back into the material in
front of it. N2V157 is nitrogen with the index 1.00031429.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 21 | 0 | 1.52508E-08 | -1.1662E-13 | 7.83384E-17 | 1.59899E-20 | -7.22908E-24 | 7.28881E-28 |
| 23 | 0 | -9.23147E-10 | 2.25315E-13 | -1.26393E-16 | 1.58659E-20 | -3.51522E-25 | -1.11972E-28 |
| 25 | 0 | 2.55822E-08 | -3.55557E-13 | -2.21879E-17 | 3.25041E-21 | -8.20304E-25 | 7.97702E-29 |
| 28 | 0 | 2.53064E-09 | -1.33794E-12 | -1.10469E-17 | -3.76252E-22 | -1.29137E-26 | 1.08061E-30 |
| 32 | 0 | -6.72468E-08 | 2.25146E-12 | 6.88454E-17 | -3.98582E-22 | 8.75403E-26 | -5.59169E-30 |
| 41 | 0 | -1.73609E-08 | -2.19959E-12 | -7.14521E-17 | -7.6208E-21 | 1.14026E-24 | -1.21463E-28 |
| 45 | 0 | 9.12071E-08 | -2.97373E-12 | -1.19624E-15 | 1.37621E-19 | 2.30309E-23 | -9.52224E-28 |
| 51 | 0 | -6.8574E-08 | -1.94597E-11 | 4.2464E-15 | -1.12292E-17 | 5.33395E-21 | -1.49893E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | -12 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the blur at the edge of the field is about 2 um. No single misprint was found that
  explains it.
- The table starts with a plane 4 mm in front of the first lens and does not give the distance of
  the reticle. With 38.22 mm from the first lens the magnification is 0.2000, the image is at the
  printed place and the path difference is smallest. So this is taken.
- The gas is not mentioned. With nitrogen (index 1.00031429, from US7154676B2) the path difference
  is 0.15 wavelength, with the index 1 it would be 7.
- Table V of the patent is the same lens with one plate more, which only changes the polarization.
  It is not listed again.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
