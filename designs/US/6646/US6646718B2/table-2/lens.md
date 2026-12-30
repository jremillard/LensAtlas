# Lithography lens for 248 nm, NA 0.83, table 2

- lens: US6646718B2/table-2
- source: US6646718B2
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 27
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.83
- wavelength_um: 0.24838
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Carl Zeiss,
from the patent "Projection objective having adjacently mounted aspheric lens surfaces". Pairs of
aspheric surfaces face each other, which allows a high numerical aperture at a short length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium 0.999982.
- Stop: surface 38.
- Numerical aperture at the object 0.2075.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.75 | 0.999982 |  |
| 2 | 359.203085922 | 16.544139898 | 1.50837298 |  |
| 3 | -367.814285018 | 0.75 | 0.999982 |  |
| 4 | 376.906582229 | 16.424149202 | 1.50837298 |  |
| 5 | -370.266896435 | 0.75 | 0.999982 |  |
| 6 | 623.868133301 | 12.000921336 | 1.50837298 |  |
| 7 | -558.943539628 | 4.488271401 | 0.999982 |  |
| 8 | -593.881163796 | 10.59793724 | 1.50837298 |  |
| 9 | -258.275165583 | 1.300130829 | 0.999982 | asphere |
| 10 | -195.52849673 | 7 | 1.50837298 | asphere |
| 11 | 114.970814112 | 27.465616009 | 0.999982 |  |
| 12 | -150.593037892 | 7 | 1.50837298 |  |
| 13 | 203.788990073 | 29.227930343 | 0.999982 |  |
| 14 | -116.847756998 | 7.000000015 | 1.50837298 |  |
| 15 | -1029423.850607139 | 26.431412586 | 0.999982 | asphere |
| 16 | -433.333706324 | 29.900058462 | 1.50837298 |  |
| 17 | -145.855178517 | 0.75 | 0.999982 |  |
| 18 | -740.439232493 | 44.983538148 | 1.50837298 |  |
| 19 | -155.998681446 | 0.75 | 0.999982 |  |
| 20 | 730.369450038 | 38.596890643 | 1.50837298 |  |
| 21 | -339.830855552 | 0.75 | 0.999982 |  |
| 22 | 159.417768241 | 52.577878183 | 1.50837298 |  |
| 23 | 457732.591606731 | 0.780542469 | 0.999982 | asphere |
| 24 | 190.812012094 | 23.738591831 | 1.50837298 |  |
| 25 | 115.67764395 | 40.245663292 | 0.999982 |  |
| 26 | -412.140976525 | 7 | 1.50837298 |  |
| 27 | 151.701098214 | 27.102188582 | 0.999982 |  |
| 28 | -319.48754308 | 7 | 1.50837298 |  |
| 29 | 236.707933198 | 42.112032397 | 0.999982 |  |
| 30 | -105.934259216 | 8.769693914 | 1.50837298 |  |
| 31 | 680.231460994 | 17.681829203 | 0.999982 |  |
| 32 | -517.056865132 | 36.235608441 | 1.50837298 |  |
| 33 | -185.271735391 | 0.764865888 | 0.999982 |  |
| 34 | 2262.402798068 | 44.431825566 | 1.50837298 |  |
| 35 | -267.329724617 | 8.198939895 | 0.999982 |  |
| 36 | 1103.186796189 | 40.827914599 | 1.50837298 |  |
| 37 | -364.593909045 | 8.28060273 | 0.999982 |  |
| 38 | infinity | -3.25 | 0.999982 | stop |
| 39 | 620.770366318 | 25.036239346 | 1.50837298 |  |
| 40 | -1858.943929157 | 0.75 | 0.999982 |  |
| 41 | 329.635686681 | 40.854820783 | 1.50837298 |  |
| 42 | -1181.581276955 | 31.972595866 | 0.999982 |  |
| 43 | -249.799136729 | 10 | 1.50837298 |  |
| 44 | 6484.262988004 | 5.61926032 | 0.999982 |  |
| 45 | -2574.687141 | 38.775298966 | 1.50837298 |  |
| 46 | -254.665255526 | 0.75 | 0.999982 |  |
| 47 | 203.34174623 | 25.409827006 | 1.50837298 |  |
| 48 | 463.496973555 | 0.75 | 0.999982 |  |
| 49 | 118.263098967 | 37.247858671 | 1.50837298 |  |
| 50 | 191.067427473 | 0.753637388 | 0.999982 |  |
| 51 | 137.671384625 | 24.859589811 | 1.50837298 |  |
| 52 | 507.5332717 | 6.693359054 | 0.999982 |  |
| 53 | infinity | 55.768369688 | 1.50837298 |  |
| 54 | infinity | 0.8 | 0.999982 |  |
| 55 | infinity | 4 | 1.50837298 |  |
| 56 | infinity | 11.99997 | 0.999982 |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | -0.778 | -1.91000417E-07 | 4.02870297E-11 | -5.55434626E-15 | 1.68245178E-19 | 2.20604311E-23 | 8.09599744E-27 |
| 10 | -0.4166 | 5.25344324E-08 | 1.26756433E-11 | -5.25489404E-15 | 7.0402397E-19 | -1.04520766E-22 | 2.06454806E-26 |
| 15 | -2116959451.782 | 1.25171476E-07 | -1.53794245E-11 | -3.12532578E-16 | 2.00967035E-19 | -2.05026124E-23 | 7.81326379E-28 |
| 23 | 0 | 2.78321477E-09 | 5.89866335E-14 | 1.19811527E-17 | -7.81165149E-22 | 1.66111023E-26 | -1.60965484E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.83. The one at the object is
  calculated with the magnification.
- Field: 8 mm x 26 mm on the wafer. Half the diagonal is 13.6 mm.
- Surface 18 is marked as aspheric in the patent, but its terms are not printed. It is entered as a
  sphere, and the trace shows that this is right.
- Stop: the text puts the diaphragm in this group of lenses. The table does not mark it. Surface 38
  is the only plane there without glass, so it is taken.
- Some spaces are filled with helium or thin air, with an index a little below that of normal air.
  The material column gives the index.
- With NA 0.83 the path difference on the axis is 0.098 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
